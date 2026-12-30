"""
Programma izveidota: 19.10.2026
Projekta galvenā programma.

Pēdējās izmaiņas: 11.11.2026 - esam atpakaļ pie attēlu sūtīšanas base64 iekodētos baitos

Programmas autors: Katrīna Anna Graudiņa, kg21076
"""
#TODO:
#   Jāuztaisa call back fcija
#   Jāliek programmai pagaidīt kamēr izburto vai pārtrauc gala teksta burtošanu (citādi to pārtver vairāk info jautājums)
from info_ieguve import laikaprog, zinas, epasts
from llm import apkopojums, bildem
#from kustibas.daktilemmas import Tveriens
import rospy
from std_msgs.msg import String
from getkey import getkey, keys
import logging
import traceback
import pazinojumi.zinojumi as zino

IZEJA = keys.ESC
PAZINO_KLUDA = "Neizdevās iegūt informāciju"
PAZINO_NEPAREDZ = "Notika kļūda"

log = logging.getLogger("burtot.main")

def izvade_5dienas(saturs, pub):

    dat = list(saturs["saturs"].keys())
    info = list(saturs["saturs"].values())
    index = 0
    ok = True
   
    while ok:
        print(str(dat[index]))
        pub.publish(str(dat[index]))
        atsl = getkey()
        
        if atsl == keys.RIGHT:
            index = (index+1)%len(dat)
        elif atsl == keys.LEFT:
            index = (index-1)%len(dat)
        elif atsl == keys.ENTER:
            print(str(info[index]))
            pub.publish(str(info[index]))
        else: ok = False
    
def apstrade(info, pub):
    print("apstrāde sākta")
    rezultats = {}
    #attēla apraksts
    if info["att64"] != None:
        print("attēls atrasts")
        try:#kkas te nepatīk
            attels = bildem.aprakstam(info["att64"])
            rezultats.update({"attēls": attels})
            print("attēlam viss ok")
        except (zino.LapaKluda, zino.SatursKluda) as e:
            log.warning(f"Trūkst attēla apraksta: {e}")
            print("Kļūdijos")
    #apkopojums
    rezultats = apkopojums.apkopo(info)

    #info izvade uz plaukstas
    #print(str(rezultats))
    print(rezultats["avots"])
    if rezultats["avots"] != "lp":
        print(rezultats["apkopojums"])
        pub.publish(rezultats["apkopojums"])
        #kkā jādabū, ka pagaida burtošanas beigas
        turp = getkey() #gaida pogas spiedienu
        pub.publish("Vēlaties vairāk informācijas? (1) - jā, (0) - nē")
        print("Vēlaties vairāk informācijas? 1 - jā, 0 - nē")
        atsl = getkey()
        if atsl == keys.N1:
            #izvēlne tam ko grib redzēt no papildus info
            #izvada faktus uz plaukstas
            pub.publish(str(rezultats["fakti"]))
            print(str(rezultats["fakti"]))
            turp = getkey()
            pub.publish(rezultats["attēls"])
            print(rezultats[""])
            #izvada attēla aprakstu
        #else: continue    
    
    elif rezultats["avots"] == "lp":
        if not rezultats["nosaukums"] == "5dienas":
            pub.publish(rezultats["saturs"])
            print(rezultats["saturs"])
        elif rezultats["nosaukums"] == "5dienas": #izvade ar izvēlni, lai nav vnk liels informācijas blāķis
            izvade_5dienas(rezultats, pub)


def mainmain():

    #lai tiek izvadīta informācija par katru kļūdu paziņojumu
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s, %(name)s, %(levelname)s, %(message)s",
        force=True
    )

    #varētu uztaisīt, ka rospy mezglu sāknē tikai, ja ir rosmasters
    rospy.init_node("burtot", anonymous=True)
    #izveido publiskotāju, kas nosūta tekstu uz ros tēmu
    pub = rospy.Publisher('/burtot/teksts', String, queue_size=10)
    rospy.sleep(1.0)
    #def vai_beidza(result): #TODO uztaisīt call back f-ciju kas apstrādā tēmas atgrieztos datus

    #sub = rospy.Subscriber('/burtojam/result', bool) #TODO nevis šei pārbauda vai robots izburtojis, bet pašā actionserver/actionclient to skatīties
    #lietotāja izvēle ko grib
    while not rospy.is_shutdown():
        try:
            ko = 0
            info = None
            print("1 - laika prognoze, 2 - ziņas, 3 - epasts")
            pub.publish("(1) - laika prognoze, (2) - ziņas, (3) - epasts")
            ko = getkey()

            if ko == IZEJA:
                break
            if ko not in ('1', '2', '3'):
                print("Nezināma izvēle")
                pub.publish("Nezināma izvēle")
                continue

            #info dabūšana
            #TODO: nomainīt uz getkey variantu
            if ko == '1': #laika prognoze
                info = laikaprog.main(pub)
            elif ko == '2': #ziņas
                info = zinas.main(pub) #TODO uztaisīt, ka var nākamo ziņu lasīt neizejot
            elif ko == '3':#epasts
                info = epasts.main(pub)#TODO uztaisīt, ka var nākamo epastu lasīt neizejot
                print("epasta saturs ir saņemts")

            if info == None: #Atcēla izvēli vai bija kļūda
                continue

            #print(str(info))
            
            #neuzrāda kļūdas iemeslu, jo ir apslēpts try
            apstrade(info, pub)
            print("apstrāde bija")#šo neizprintēja, kkur pirms tam kļūda

            turp = getkey() #gaida līdz ir uzspiesta kāda tastatūras poga
            print("Enter - turpināt, ESC - iziet")
            pub.publish("Enter - turpināt, ESC - iziet")
            cont = getkey()
            if cont == IZEJA or rospy.is_shutdown():
                break
            elif cont == keys.ENTER:
                continue

        except (zino.LapaKluda, zino.SatursKluda) as e:
            print(f"Informācijas apstrāde neizdevās: {e}")
            print(PAZINO_KLUDA)
            pub.publish(PAZINO_KLUDA)
        except (rospy.ROSInterruptException, KeyboardInterrupt):
            break
        #Šis man neko neizsaka
        except Exception:
            traceback.print_exc()
            log.exception("Neparedzēta kļūda")
            print(PAZINO_NEPAREDZ)
            pub.publish(PAZINO_NEPAREDZ)

if __name__ == "__main__":
    mainmain()
