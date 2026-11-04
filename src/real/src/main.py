"""
Programma izveidota: 19.10.2026
Projekta galvenā programma.

Programmas autors: Katrīna Anna Graudiņa, kg21076
"""
from info_ieguve import laikaprog, zinas, epasts
from llm import apkopojums, bildem
from kustibas.daktilemmas import Tveriens

t = Tveriens()

def mainmain():
    rospy.init_node("burtot", anonymous=True)
    #lietotāja izvēle ko grib
    ko = 0
    ko = input("1 - laika prognoze, 2 - ziņas, 3 - epasts")
    #info dabūšana
    if ko == '1': #laika prognoze
        info = laikaprog.main()
    elif ko == '2': #ziņas
        info = zinas.main()
    elif ko == '3':#epasts
        info = epasts.main()

    rezultats = {}
    #normalizācija
    if info["atts"] != None:
        bilde = bildem.aprakstam(info["nosaukums"], info["atts"])

    #apkopojums
    apkopots = apkopojums.apkopo(info)

    rezultats = apkopots
    rezultats.update({"attēls": bilde})

    print(str(rezultats))
    #info izvade uz plaukstas
    t.burtot(rezultats["apkopojums"])

mainmain()
