"""
Programma izveidota: 16.11.2026

Programma veidota lai izmēģinātu piekļūstamības koka izmantošanu informācijas iegūšanai.
Rezultāts - nemaz tik viegli nav iegūt saturu, šis paņems laiku. Uz kvali nav vairs jēgas šo iespringt.

Autors: Katrīna Anna Graudiņa
"""

from playwright.sync_api import sync_playwright

LASAMIE = ["heading", "text", "paragraph", "link", "listitem"]

def lasamais(mezgls, rez=None):
    if rez == None:
        rez = []
    else: rez

    berni = mezgls.get("children") or []
    if not berni and mezgls.get("name"):
        rez.append(mezgls["name"])
    for b in berni:
        lasamais(b, rez)

    return rez

def rakstu_nos(mezgls, rez):
    if rez == None:
        rez = []
    else: rez

    #atrod main saturu
    #izvelk raksta nosaukumu
    #atgriež sarakstu no rakstu nosaukumiem & saitēm

with sync_playwright() as p:
    parluks = p.firefox.launch(headless=False)
    lapa = parluks.new_page()
    lapa.goto("https://lsm.lv")
    article = lapa.query_selector("article")
    koks = lapa.accessibility.snapshot(root=article, interesting_only=False)

    if koks:
        for teksts in lasamais(koks):
            print(teksts)

        else:
            print("nav piekļūstamības koka")

    parluks.close()
