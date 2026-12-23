'''
Programma izveidota: 09.10.2026

Šī programma izgūst informāciju no portāla lsm.lv. 

Pēdējās izmaiņas: 13.12.2026 - Kļūdu apstrāde

Autors: Katrīna Anna Graudiņa, kg21076
'''
from bs4 import BeautifulSoup
import requests
import base64
import rospy
import logging
import pazinojumi.zinojumi as zino #dažādi paziņojumi

from playwright.sync_api import sync_playwright, Error as pwError, TimeoutError as pwTimeout #lsm.lv neļauj vnk noskrāpēt visu informaciju, tāpēc lapu atver pārlūkā un tādā veidā piekļūst datiem.

#testēšanai
from getkey import getkey, keys


SAITE_BAZE = 'https://www.lsm.lv'
LAIKA_LIM_L = 30000 #ms lapas atvēršanas laika limits
LAIKA_LIM_A = 20000 #ms attēla iegūšanas laika limits
ATT_IZM = 10*1024*1024 #baiti max attēla izmērs
PAZINO_KLUDA = "Neizdevās ielādēt ziņas" #ziņojums lietotājam, ka ziņu iegūšana neizdodas

log = logging.getLogger("burtot.zinas")

"""
f-cija html_izguve()
 kā rezultātu atgriež parsētu html saturu(?),
 kas iegūts no lapas bāzes saites apvienotas ar funkcijai padoto saites turpinājumu. saite tiek atvērta pārlūkā ar playwright moduļa lapas mainīgo lapa.
"""
def html_izguve(lapa, url=''):
    saite = SAITE_BAZE+url
    try:
        rez = lapa.goto(saite, wait_until='domcontentloaded', timeout=LAIKA_LIM_L)
        html = lapa.content()
    except pwTimeout as e:
        raise zino.LapaKluda(f"Pārsniegts gaidīšanas laiks: {saite}") from e
    except pwError as e:
        raise zino.LapaKluda(f"Neizdevās atvērt {saite}: {e}") from e

    if rez is not None and rez.status >= 400:
        raise zino.LapaKluda(f"HTTP {rez.status}: {saite}")

    return BeautifulSoup(html, 'html.parser')

"""
f-cija izgut_vardnicu()
 kā rezultātu atgriež vārdnīcas tipa mainīgo, kas satur nosaukumu kā atslēgu un lapas saiti kā vērtību
"""
def izgut_vardnicu(lapa, mode, saite=''):
    zupa = html_izguve(lapa, saite)
    if mode == 'kateg':
        atrast = 'body nav .dropdown'
        konkr = 'a'
    elif mode == 'rnos':
        atrast = 'main article a'
        konkr = 'span'
    else:
        raise ValueError(f"Neatpazīts režīms: {mode}")

    saraksts = zupa.select(atrast)
    ieguts = {} 

    for s in saraksts:
        tags = s.find(konkr)
        if tags:
            nos = tags.text.strip()
            if mode == "kateg":
                saite = tags.get('href') 
            elif mode == "rnos":
                saite = s.get('href')
            if saite:
                ieguts.update({nos:saite})
            else: 
                raise zino.SatursKluda(f"Ierakstam '{nos}' nav saites")

    if not ieguts:
        raise zino.SatursKluda(f"Nav atrasts neviens ieraksts (režīms '{mode}'); \nIespējams mainīta lapas struktūra")
    return ieguts

"""
palīgf-cija ir_p_nav_div_class()
 palīdz, meklējot izmētātās raksta daļas, izfiltrēt liekos tekstus
"""
def ir_p_nav_div_class(tag):
    return tag.name == 'p' and not tag.find_parent('div', class_='note align-right')

"""
f-cija raksts()
 kā rezultātu atgriež padotās saites lapā esošā raksta tekstu un attēlu
"""
def raksts(lapa, saite):
    zupa = html_izguve(lapa, saite)
    raksts = ""

    tmp = zupa.find('body').find(class_='article-lead')
    if tmp is None:
        raise zino.SatursKluda("Nav atrasts raksta ievads")
    raksts += tmp.text.strip()

    saturs = zupa.find('body').find(class_='article__body')
    if saturs is None:
        raise zino.SatursKluda("nav atrasts raksta saturs (article__body)")
    for r in saturs.find_all(ir_p_nav_div_class):
        raksts += r.text.strip() + ' '

    raks = zupa.find('article')
    if raks is not None:
        tmp = raks.find('img')
    else: tmp = None

    if tmp != None:
        atts = tmp.get('src')
        if atts:
            att64 = attels(lapa, atts)
        else: att64 = None
    else: att64 = None
    
    #print(raksts)
    return raksts, att64

"""
f-cija izvelne()
 kā rezultātu atgriež lietotāja izvēlēto vērtību
 nodrošina navigācijas un izvēles iespējas vārdnīcas tipa mainīgā atlēgās ?
"""
def izvelne(vardnica, pub): #Gan jau var papildnāt ar stāvokļiem (modes), lai atšķiras darbība kā vajag
    if not vardnica:
        raise zino.SatursKluda("Izvēlne tukša")
    index = 0

    while True:
        items = list(vardnica.items()) #[('nos', 'saite')]
        nos, saite = items[index]

        print(nos)
        if pub is not None:
            pub.publish(nos)

        key = getkey()

        if key == keys.RIGHT:
            index = (index+1)%len(items)
        elif key == keys.LEFT:
            index = (index-1)%len(items)
        elif key == keys.ENTER:
            return items[index]
        else:
            return

"""
f-cija attels()
 kā mainīgo atgriež no padotās attēla saites (atts) izgūtā attēla saturu iekodētu base64 ?
"""
def attels(lapa, atts):
    try:
        res = lapa.context.request.get(atts, headers={"Referer": lapa.url}, timeout=LAIKA_LIM_A)
    except pwTimeout as e:
        raise ValueError(f"pārsniegts attēla gaidīšanas laiks: {atts}") from e
    except pwError as e:
        raise ValueError(f"attēla lejupielādes kļūda: {atts}: {e}") from e
    
    if not res.ok: #ja pieprasījums neizpildās
        raise ValueError(f"lejupielādes kļūda: {res.status}")
    
    att_b = res.body()
    if len(att_b) > ATT_IZM:
        raise ValueError(f"attēls pārāk liels: {len(att_b)} baiti")
    att_64 = base64.b64encode(att_b).decode("ascii")
    #pārbaude
    ctype = res.headers.get("content-type", "")
    if not ctype.startswith("image/"): 
        raise ValueError(f"nav attēls: {ctype}")

    return att_64

"""
def main()
 kā mainīgo atgriež vārdnīcas tipa mainīgo info, kas satur raksta nosaukumu, saturu, base64 iekodētu attēlu un avota marķējumu 'lsm'
 apakšprogrammas zinas.py galvenā f-cija, kas visas apakšf-cijas izsauc paredzētajā secībā.
"""
def main(pub=None):
    #if not rospy.core.is_initialized("burtot"):
    #    rospy.init_node("burtot", anonymous=True)
    #    pub = rospy.Publisher('/burtot/teksts', String, queue_size=10)

    try:
        with sync_playwright() as p:
            try:
                parluks = p.firefox.launch(headless=False)
            except pwError as e:
                raise zino.LapaKluda(f"Neizdevās palaist pārlūku: {e}") from e

            try:
                lapa = parluks.new_page()

                kategorijas = izgut_vardnicu(lapa, "kateg")

                #izvēlne
                izvkat = izvelne(kategorijas, pub)
                if izvkat is None:
                    log.info("Lietotājs atcēla izvēli")
                    return None
        
                #iegūst kategorijas rakstu nosaukumus un saites uz tiem
                raksti = izgut_vardnicu(lapa, "rnos", izvkat[1])
                #izvēlne
                izvraksts = izvelne(raksti, pub)
                if izvraksts is None:
                    log.info("Lietotājs atcēla izvēli")
                    return None

                #iegūst raksta saturu (tekstu)
                saturs, att64 = raksts(lapa, izvraksts[1])

                info = {"nosaukums": izvraksts[0], "saturs": saturs, "att64": att64, "avots": "lsm"}

                return info
            
            finally:
                parluks.close()

    except (zino.LapaKluda, zino.SatursKluda, ValueError) as e:
        log.exception(f"Ziņu iegūšana neizdevās: {e}")
        if pub is not None:
            pub.publish(PAZINO_KLUDA)
        return None

if __name__=="__main__":
    main()