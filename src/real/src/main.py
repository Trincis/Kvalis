"""
Programma izveidota: 19.10.2026
Projekta galvenā programma.

Pēdējās izmaiņas: 05.11.2026 - pievienots publiskotājs, lai nosūtītu tekstus izvadīšanai uz robotplaukstas, pamainīts izvads pie 5 dienu laika prognozes

Programmas autors: Katrīna Anna Graudiņa, kg21076
"""
from info_ieguve import laikaprog, zinas, epasts
from llm import apkopojums, bildem
#from kustibas.daktilemmas import Tveriens
import rospy
from std_msgs.msg import String
from getkey import getkey, keys

#t = Tveriens()

def mainmain():
    rospy.init_node("burtot", anonymous=True)
    #izveido publiskotāju, kas nosūta tekstu uz ros tēmu
    pub = rospy.Publisher('/burtot/teksts', String, queue_size=10)
    #lietotāja izvēle ko grib
    ko = 0
    ko = input("1 - laika prognoze, 2 - ziņas, 3 - epasts")
    #info dabūšana
    if ko == '1': #laika prognoze
        info = laikaprog.main(pub)
    elif ko == '2': #ziņas
        info = zinas.main(pub)
    elif ko == '3':#epasts
        info = epasts.main(pub)

    rezultats = {}
    #normalizācija
    if info["atts"] != None:
        bilde = bildem.aprakstam(info["nosaukums"], info["atts"])

    #apkopojums
    apkopots = apkopojums.apkopo(info)

    rezultats = apkopots
    #rezultats.update({"attēls": bilde})

    print(str(rezultats))
    #info izvade uz plaukstas
    if rezultats["avots"] != "lp":
        pub.publish(rezultats["apkopojums"])
    elif rezultats["avots"] == "lp":
        if not rezultats["nosaukums"] == "5dienas":
            pub.publish(rezultats["saturs"])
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




mainmain()
