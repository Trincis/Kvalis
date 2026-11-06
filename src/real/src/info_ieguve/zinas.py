'''
Programma izveidota: 09.10.2026

Šī programma izgūst informāciju no portāla lsm.lv. 

Pēdējās izmaiņas: 21.10.2026 - nomainīju rakstu nosaukumu meklēšanas kritērijiem vienu no daļām no klases vērtības uz article. Tagad arī reģionu sadaļu var aplūkot

TODO:
    kkas reģionu sadaļā joprojām neiet. Izvēloties 1.rakstu, saite atgriežas tukša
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

def html_izguve(lapa, url=''):
    saite = SAITE_BAZE+url
    lapa.goto(saite, wait_until='domcontentloaded')
    html = lapa.content()    

    return BeautifulSoup(html, 'html.parser')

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
    ieguts = {}

    for s in saraksts:
        tags = s.find(konkr)
        if tags:
            nos = tags.text.strip()
            if mode == "kateg":
                saite = tags.get('href') #nez... šis der kategorijām, bet rakstu nosaukumiem nē. tur ir saite <a> un nosaukums <a>-<span>, so... es nez...
            elif mode == "rnos":#reāli nesaprotu kur šim varētu pazust saite...
                saite = s.get('href')
            if saite:
                ieguts.update({nos:saite})
            else: return -1 #kļūdas paziņojums

    return ieguts

def ir_p_nav_div_class(tag):
    return tag.name == 'p' and not tag.find_parent('div', class_='note align-right')

def raksts(lapa, saite):
    zupa = html_izguve(lapa, saite)
    raksts = ""

    tmp = zupa.find('body').find(class_='article-lead')
    raksts += tmp.text.strip()

    for r in zupa.find('body').find(class_='article__body').find_all(ir_p_nav_div_class):
        raksts += r.text.strip() + ' '

    #TODO dabū saiti uz attēlu, bet attēlu nevar iegūt pēc tam, kad aizvērts logs
    tmp = zupa.find('article').find('img')
    atts = tmp.get('src')
    #att64 = attels(lapa, atts)
    
    #print(raksts)
    return raksts, atts, #att64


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

def attels(lapa, atts):
    res = lapa.context.request.get(atts, headers={"Referer": lapa.url})
    if not res.ok:
        raise ValueError(f"lejupielādes kļūda: {res.status}")
    print("page closed? ", lapa.is_closed())#pārbaudei
    att_b = res.body()
    att_64 = base64.b64encode(att_b).decode("ascii")
    #pārbaude
    ctype = res.headers.get("content-type", "")
    if not ctype.startswith("image/"):
        raise ValueError(f"nav attēls: {ctype}")

    return att_64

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
        saturs, atts = raksts(lapa, izvraksts[1])

        info = {"nosaukums": izvraksts[0], "saturs": saturs, "atts": atts, "avots": "lsm"}

        #TODO attēlu nevar dabūt pēc tam, kad aizvērts logs
        #print(info["atts"])
        #r = requests.get(info["att"], allow_redirects=True)
        #print(r.ok)
        return info

if __name__=="__main__":
    main()
