'''
Programma izveidota: 09.10.2026

Šī programma izgūst informāciju no portāla lsm.lv. 

Pēdējās izmaiņas: 13.10.2026 - raksts_teksts() filtrē lieko informāciju pēc klases (ir_p_nav_div_class)
Autors: Katrīna Anna Graudiņa, kg21076
'''
from bs4 import BeautifulSoup
import requests
from playwright.sync_api import sync_playwright #lsm.lv neļauj vnk noskrāpēt visu informaciju, tāpēc lapu atver pārlūkā un tādā veidā piekļūst datiem.

#testēšanai
from getkey import getkey, keys


SAITE_BAZE = 'https://www.lsm.lv'

def html_izguve(lapa, url=''):
    saite = SAITE_BAZE+url
    lapa.goto(saite, wait_until='networkidle')
    html = lapa.content()    

    return BeautifulSoup(html, 'html.parser')

def kategorijas_izgut(lapa):
    zupa = html_izguve(lapa)

    saraksts = zupa.find('body').find('nav').find_all(class_='dropdown')

    kategorijas = {}

    for s in saraksts:
        a = s.find('a')
        if a:
            kateg = a.text.strip()
            saite = a.get('href')
            kategorijas.update({kateg:saite})

    
    for k in kategorijas.keys():
        print(k)

    return kategorijas

def rakstu_nosaukumi(lapa, saite):
    zupa = html_izguve(lapa, saite)
    saraksts = zupa.find('main').find(class_='col-12 col-lg-8').find_all('a')

    virsraksti = {}

    for s in saraksts:
        teksts = s.find('span')
        if teksts:
            nos = teksts.text.strip()
            saite = s.get('href')

            virsraksti.update({nos:saite})

    return virsraksti

def ir_p_nav_div_class(tag):
    return tag.name == 'p' and not tag.find_parent('div', class_='note align-right')

def raksts_teksts(lapa, saite):
    zupa = html_izguve(lapa, saite)
    raksts = ""

    tmp = zupa.find('body').find(class_='article-lead')
    raksts += tmp.text.strip()

    for r in zupa.find('body').find(class_='article__body').find_all(ir_p_nav_div_class):
        raksts += r.text.strip() + ' '

    #testēšanai
    print(raksts)

    return raksts

#testēšanai
def izvelne(vardnica): #Gan jau var papildnāt ar stāvokļiem (modes), lai atšķiras darbība kā vajag
    index = 0

    while True:
        items = list(vardnica.items()) #[('nos', 'saite')]
        nos, saite = items[index]

        print(nos)

        key = getkey()

        if key == keys.RIGHT:
            index = (index+1)%len(items)
        elif key == keys.LEFT:
            index = (index-1)%len(items)
        elif key == keys.ENTER:
            return saite
        else:
            return -1

if __name__ == "__main__":
    with sync_playwright() as p:
        parluks = p.firefox.launch(headless=False)
        lapa = parluks.new_page()

        kategorijas = kategorijas_izgut(lapa)

        #izvēlne
        izvkat = izvelne(kategorijas)

        raksti = rakstu_nosaukumi(lapa, izvkat)

        izvraksts = izvelne(raksti)

        raksts_teksts(lapa, izvraksts)


