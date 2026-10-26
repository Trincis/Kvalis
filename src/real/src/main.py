"""
Programma izveidota: 19.10.2026
Projekta galvenā programma.

Programmas autors: Katrīna Anna Graudiņa, kg21076
"""
from info_ieguve import laikaprog, zinas, epasts
from llm import apkopojums
from kustibas.daktilemmas import Tveriens

t = Tveriens()

def mainmain():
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
    #apkopojums
    res = apkopojums.apkopo(info)
    print(res)
    #info izvade uz plaukstas
    t.burtot(res)

mainmain()
