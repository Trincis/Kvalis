'''
24.08.2026
Šī programma izgūst ziņu portāla rakstu virsrakstus, kas tiek saglabāti sarakstā 'virsraksti'. Tos var apskatīt pārvietojoties pa sarakstu ar bultiņām (kreisi, labi)
TODO: Pārveidot, lai izgūst LSM ziņas or smth LV, lai nav čakars. Būtu labi arī kkā dabūt, ka var izvēlēties kuru rakstu lasītu un tad atvērt to rakstu (tāpat izgūt, kā virsrakstus lkm)
izmēģināju iespēju šķirstīt virsrakstus ar ģeneratora palīdzību:
    + starp burtiem var šķirstīt virsrakstus, jā...
    + nav jāmokas ar pavedieniem (threadiem)
    - ilgs burtošanas sākuma laiks
    - tāpat jāsagaida burta pabeigšana
    - grūti uztrāpīt laikā, kad var pāršķirt
    - vnk nav patīkams jau testēšanā... daudz trakāks būs lietošanā

Izmēģināju ar pavedieniem:
    + ir tas, ko gribēju - pārtrauc burtošanas vidū un sāk nākamo
    - man visu laiku kkas plīst :')
Autors: Katrīna Anna Graudiņa

pēdējais jauninājums: 14.09.2026
'''
from bs4 import BeautifulSoup
import requests
import rospy
from getkey import getkey, keys
import sys
import time
import threading
from kustibas.zimes import Tveriens

def urlis(url):
    #url='https://www.lsm.lv/'
    response = requests.get(url)

    return BeautifulSoup(response.text, 'html.parser')

soup = urlis('https://www.lsm.lv/')
links = soup.find('body').find_all('a')

virsraksti = {}

for link in links:
    h2 = link.find('h2')
    if h2:
        title = h2.text.strip()
        href = link.get('href')
        virsraksti.update({title:href})

index = 0

t = Tveriens()
#generators = None

mode = 'nosaukums'
while True:
    items = list(virsraksti.items()) #[('title', 'link')]
    nos, links = items[index]
    
    if mode == 'nosaukums':
        print(nos)
        t.interrupt()
        rospy.sleep(1.0)
        t.burtosana_async(nos)

    key = getkey()
    if key == keys.RIGHT:
        mode = 'nosaukums'
        t.interrupt()
        index = (index-1)%len(items)
    elif key == keys.LEFT:
        mode = 'nosaukums'
        t.interrupt()
        index = (index+1)%len(items)
    elif key == keys.ENTER and mode == 'nosaukums':
        mode = 'raksts'
        t.interrupt()
        rospy.sleep(1.0)
        #print("drīzumā...")
        #aiziet uz raksta saiti
        soup2 = urlis(links)
        raksts = ""
        #skrāpē visu <p>
        for p in soup2.find('body').find_all('p'):
            raksts += p.text.strip() + ' '
        #izvada rokā
        #print(raksts)
        t.burtosana_async(raksts)
        #dod iespēju paiet atpakaļ?
        #break
    elif key == keys.BACK and mode == 'raksts':
        mode = 'nosaukums'
        t.interrupt()
    else:
        t.interrupt
        print("Izeja")
        break

