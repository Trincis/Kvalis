'''
Programma izveidota: 09.10.2026

Šī programma izgūst informāciju no portāla lsm.lv. 

Pēdējās izmaiņas: 17.11.2026 - f-ciju komentāri

Autors: Katrīna Anna Graudiņa, kg21076
'''
from bs4 import BeautifulSoup
import requests
from playwright.sync_api import sync_playwright #lsm.lv neļauj vnk noskrāpēt visu informaciju, tāpēc lapu atver pārlūkā un tādā veidā piekļūst datiem.
import base64
from std_msgs.msg import String
import rospy

#testēšanai
from getkey import getkey, keys


SAITE_BAZE = 'https://www.lsm.lv'

"""
f-cija html_izguve()
 kā rezultātu atgriež parsētu html saturu(?),
 kas iegūts no lapas bāzes saites apvienotas ar funkcijai padoto saites turpinājumu. saite tiek atvērta pārlūkā ar playwright moduļa lapas mainīgo lapa.
"""
def html_izguve(lapa, url=''):
    saite = SAITE_BAZE+url
    lapa.goto(saite, wait_until='domcontentloaded')
    html = lapa.content()    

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
        #kļūda
        print("Neatpazīta izvēle")
        return -1

    saraksts = zupa.select(atrast)
    ieguts = {} #es pat nezinu ko es te mainīju, bet paliku šeit?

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
            else: return -1 #kļūdas paziņojums, ja mainīgais mode ir neatpazīstama/kļūdaina vērtība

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
    raksts += tmp.text.strip()

    for r in zupa.find('body').find(class_='article__body').find_all(ir_p_nav_div_class):
        raksts += r.text.strip() + ' '

    tmp = zupa.find('article').find('img')#TODO pārbaude vai ir attēla saite, ja neatrod, tad atgriež None
    if tmp != None:
        atts = tmp.get('src')
        att64 = attels(lapa, atts)
    else: att64 = None
    
    #print(raksts)
    return raksts, att64

"""
f-cija izvelne()
 kā rezultātu atgriež lietotāja izvēlēto vērtību
 nodrošina navigācijas un izvēles iespējas vārdnīcas tipa mainīgā atlēgās ?
"""
def izvelne(vardnica, pub): #Gan jau var papildnāt ar stāvokļiem (modes), lai atšķiras darbība kā vajag
    index = 0

    while True:
        items = list(vardnica.items()) #[('nos', 'saite')]
        nos, saite = items[index]

        print(nos)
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
    res = lapa.context.request.get(atts, headers={"Referer": lapa.url})
    if not res.ok: #ja pieprasījums neizpildās
        raise ValueError(f"lejupielādes kļūda: {res.status}")
    #print("page closed? ", lapa.is_closed())#pārbaudei vai lapa bija aizvērusies pirms mēģināja iegūt attēlu
    att_b = res.body()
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

    with sync_playwright() as p:
        parluks = p.firefox.launch(headless=False)
        lapa = parluks.new_page()

        kategorijas = izgut_vardnicu(lapa, "kateg")

        #izvēlne
        izvkat = izvelne(kategorijas, pub)
        
        #iegūst kategorijas rakstu nosaukumus un saites uz tiem
        raksti = izgut_vardnicu(lapa, "rnos", izvkat[1])
        #izvēlne
        izvraksts = izvelne(raksti, pub)
        
        #iegūst raksta saturu (tekstu)
        saturs, att64 = raksts(lapa, izvraksts[1])

        info = {"nosaukums": izvraksts[0], "saturs": saturs, "att64": att64, "avots": "lsm"}

        return info

if __name__=="__main__":
    main()
