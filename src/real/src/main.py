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

#t = Tveriens()

def mainmain():
    cont = 1
    while cont:
        #varētu uztaisīt, ka rospy mezglu sāknē tikai, ja ir rosmasters
        rospy.init_node("burtot", anonymous=True)
        #izveido publiskotāju, kas nosūta tekstu uz ros tēmu
        pub = rospy.Publisher('/burtot/teksts', String, queue_size=10)
        #def vai_beidza(result): #TODO uztaisīt call back f-ciju kas apstrādā tēmas atgrieztos datus

        #sub = rospy.Subscriber('/burtojam/result', bool) #TODO nevis šei pārbauda vai robots izburtojis, bet pašā actionserver/actionclient to skatīties
        #lietotāja izvēle ko grib
        ko = 0
        info = None
        ko = input("1 - laika prognoze, 2 - ziņas, 3 - epasts")
        #info dabūšana
        #TODO: nomainīt uz getkey variantu
        if ko == '1': #laika prognoze
            info = laikaprog.main(pub)
        elif ko == '2': #ziņas
            info = zinas.main(pub) #TODO uztaisīt, ka var nākamo ziņu lasīt neizejot
        elif ko == '3':#epasts
            info = epasts.main(pub)#TODO uztaisīt, ka var nākamo epastu lasīt neizejot

        rezultats = {}
        #normalizācija
        if info["att64"] != None:
            attels = bildem.aprakstam(info["att64"])
            rezultats.update({"attēls": attels})

        #apkopojums
        apkopots = apkopojums.apkopo(info)

        rezultats = apkopots

        print(str(rezultats))
        #info izvade uz plaukstas
        print(str(rezultats))
        if rezultats["avots"] != "lp":
            pub.publish(rezultats["apkopojums"])
            #kkā jādabū, ka pagaida burtošanas beigas
            pub.publish("Vēlaties vairāk informācijas? (1) - jā, (0) - nē")
            print("Vēlaties vairāk informācijas? 1 - jā, 0 - nē")
            atsl = getkey()
            if atsl == keys.N1:
                #izvēlne tam ko grib redzēt no papildus info
                #izvada faktus uz plaukstas
                pub.publish(str(rezultats["fakti"]))
            #else: continue


        elif rezultats["avots"] == "lp":
            if not rezultats["nosaukums"] == "5dienas":
                pub.publish(rezultats["saturs"])
                print(rezultats["saturs"])
            elif rezultats["nosaukums"] == "5dienas": #izvade ar izvēlni, lai nav vnk liels informācijas blāķis
                dat = list(rezultats["saturs"].keys())
                info = list(rezultats["saturs"].values())
                index = 0
                ok = True

                while ok:
                    atsl = getkey()
                    print(str(dat[index]))
                    pub.publish(str(dat[index]))
    
                    if atsl == keys.RIGHT:
                        index = (index+1)%len(dat)
                    elif atsl == keys.LEFT:
                        index = (index-1)%len(dat)
                    elif atsl == keys.ENTER:
                        print(str(info[index]))
                        pub.publish(str(info[index]))
                    else: ok = False

        key = getkey()
        print("spiediet ESC, lai aizvērtu programmu. Citādi turpiniet ar nākamo izvēli")
        #viņš baigi ieloopo... nav forši
        #TODO salabot šo cilpošanu, lai nav nekā dīvaina
        if key == keys.ESC or rospy.is_shutdown():
            cont = 0
        else : cont = 1


mainmain()
