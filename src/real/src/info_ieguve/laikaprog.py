"""
06.10.2026
laikaprog.py
Programma ar OpenWeather API pieprasījumiem iegūst laika prognozes datus. 
Kā rezultātu izvada laika prognozes datus.

Pēdējie jauninājumi: 17.11.2026 - komentāri

Autors: Katrīna Anna Graudiņa, kg21076
"""
import requests
import os
import logging

"""
import sys
sys.path.insert(0, "../pazinojumi")

import zinojumi as zino
"""

import pazinojumi. zinojumi as zino
from datetime import date, datetime, timedelta
from getkey import getkey, keys

tagad = datetime.now()

API_KEY = os.getenv("LP_KEY")

LAIKA_LIM = 10 #s laika prognozes pieprasījuma max gaidīšanas laiks
PAZINO_KLUDA = "Neizdevās iegūt laika prognozi"

API_KLUDA = {401: "Laika prognozes API atslēga nestrādā (HTTP: 401)",
             404: "Laika prognozes dati nav atrasti (HTTP: 404)",
             429: "Pārsniegts Laika prognozes API pieprasījumu limits (HTTP: 429)"}

log = logging.getLogger("burtot.laikaprog")

pilseta = "Riga"

virzieni = { 0 :"Z", 1 : "ZA", 2 : "A", 3 : "DA", 4 : "D", 5 : "DR", 6 : "R", 7 : "ZR"} #vēja virzieni. 0 grādi ir ziemeļvējš, 90 grādi - austrumu vējš, 180 grādi -  dienvidu vējš un 270 grādi - rietumu vējš

norm_apstakli = { 2: 6, 3: 3, 5: 4, 6: 5, 7: 2, 8: 1} #lai izvēlētos, manuprāt, nelabvēlīgākos laikapstākļus
"""
jaunais nr - laikapstākļi
1 - skaidrs/mākoņains
2 - migla (tur gan arī ir tornado, kkādi atmosfēras laikapstākļi)
3 - smidzina
4 - lietus #nezin kāpēc lietu apzīmē ar smidzina :'(
5 - sniegs
6 - negaiss (Thunderstorm)
"""

"""
f-cija veja_virziens()
 kā rezultātu atgriež vēja virziena apzīmējumu atbilstoši padotajam vēja virziena leņķim.
Vēja virziena pārveide no leņķa grādiem uz burtu apzīmējumiem
"""
def veja_virziens(dati):
    for key, value in virzieni.items():
        if int(dati/45) == key: #dalījuma veselais skaitlis tiek izmantots vēja virziena noteikšanai
            return value

"""
f-cija laiks_tagad()
 kā rezultātu atgriež izvadei uz robotizētās plaukstas sagatavotu tekstu par šodienas datumu un šībrīža laikapstākļiem.
"""
def laiks_tagad():
    try:
        laikaprog_dati = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={pilseta}&appid={API_KEY}&units=metric&lang=la", timeout=LAIKA_LIM) #prasījuma izsaukums
    except requests.Timeout:
        raise zino.LapaKluda("Pārsniegts laika prognozes pieprasījuma gaidīšanas laiks") from None
    except requests.ConnectionError:
        raise zino.LapaKluda("Nav savienojuma") from None
    except requests.RequestException as e:
        raise zino.LapaKluda(f"Laika prognozes pieprasījuma kļūda: {type(e).__name__}")

    try: 
        apstakli = laikaprog_dati.json()['weather'][0]['description']
        temp = laikaprog_dati.json()['main']['temp']
        jutas = laikaprog_dati.json()['main']['feels_like']
        vejs = laikaprog_dati.json()['wind']['speed']
        vvirz = veja_virziens(int(laikaprog_dati.json()['wind']['deg']))
        
        nokrisni = None
        if 'rain' in laikaprog_dati.json():
            nokrisni = laikaprog_dati.json()['rain']['1h']
        elif 'snow' in laikaprog_dati.json():
            nokrisni = laikaprog_dati.json()['snow']['1h']
    except (KeyError, IndexError, TypeError, ValueError) as e:
        raise zino.SatursKluda(f"Nekorekta laika prognozes atbilde (trūkst vai nederīgs lauks {e!r})")

    datums = tagad.strftime("%d.%m.%Y")

    teksts = (f"Datums ({datums}) {apstakli} temperatūra ({temp})C sajūta kā ({jutas})C Vēja ātrums ({vejs}) m/s vēja virziens {vvirz}")
    if nokrisni:
        teksts += (f" nokrišņi ({nokrisni}) mm/h")

        print(teksts)
        return teksts
    else:
        raise zino.LapaKluda(API_KLUDA.get(laikaprog_dati.status_code, f"Laika prognozes API kļūda: HTTP {laikaprog_dati.status_code}"))
"""
f-cija dati_teksta()
 ievieto laikaprognozes API atgrieztos datus izvadāmā teksta veidnē
 kā rezultātu atgriež simbolu virkni ar laika prognozes daiem - datumu, laikapstākļiem, min, max temperatūru, vēja ātrumu un virzienu
sakarā ar API īpatnībām, šī f-cija strādā tikai vairāku dienu laika prognozes pieprasījumiem
"""
def dati_teksta(diena, prog_dati):
    kods = 0
    apstkods = 0 #pagaidu mainīgais, lai iemācītos dabūt datus
    apstapr = None
    mintemp = 44 #augstākā temperatūra salīdzināšanai
    maxtemp = 0
    vejsa = 0
    vejsv = None
    try:
        for dati in prog_dati.json()['list']:
            dlaiks = datetime.fromtimestamp(dati['dt'])
            if dlaiks.date() == diena:
                tmp = dati['weather'][0]['id']//100
                kods = norm_apstakli[tmp]
                if apstkods < kods:
                    apstkods = kods
                    apstapraksts = dati['weather'][0]['description']
                if dati['main']['temp_max'] > maxtemp: maxtemp = dati['main']['temp_max']
                if dati['main']['temp_min'] < mintemp: mintemp = dati['main']['temp_min']
                if dlaiks.hour == 15:
                    vejsa = dati['wind']['speed']
                    vejsv = veja_virziens(dati['wind']['deg'])
    except (KeyError, IndexError, TypeError, ValueError) as e:
        raise zino.SatursKluda("Nekorekta laika prognozes atbilde (trūkst vai nederīgs lauks {e!r})")
    if apstkods == 0:
        raise zino.SatursKluda(f"Nav laika prognozes datu izvēlētajai dienai {diena}")

    datums = tagad.strftime("%d.%m.%Y")
    teksts = (f"Datums ({datums}) {apstapraksts} zemākā temperatūra ({mintemp}) augstākā temperatūra ({maxtemp}) Vēja ātrums ({vejsa}) m/s vēja virziens {vejsv}  ")
    
    return teksts

"""
f-cija viena_diena()
 kā rezultātu atgriež simbolu virkni, kas satur izvadāmo tekstu par vienas izvēlētās dienas laika prognozi
"""
def viena_diena(dienas): #0 - šodien, 1 - rīt, 4 - aiz-aiz-parīt
    #dienu izvēlne (iegūst dienu)
    diena, idx = izvelne(dienas)
    try:
        prog_dati = requests.get(f"https://api.openweathermap.org/data/2.5/forecast?q={pilseta}&appid={API_KEY}&units=metric&lang=la")
    except requests.Timeout:
        raise zino.LapaKluda("Pārsniegts laika prognozes pieprasījuma gaidīšanas laiks") from None
    except requests.ConnectionError:
        raise zino.LapaKluda("Nav savienojuma") from None
    except requests.RequestException as e:
        raise zino.LapaKluda(f"Laika prognozes pieprasījuma kļūda: {type(e).__name__}")
    #diena = (tagad + timedelta(days = d)).date()

    saturs = dati_teksta(diena, prog_dati)
    
    print(saturs)
    return saturs


"""
f-cija piecas_dienas()
 kā rezultātu atgriež sarakstu ar simbolu virknēm, kas satur izvadāmo tekstu par piecu dienu laika prognozi
"""
def piecas_dienas(dienas):
    #print("Piecas dienas")
    try:
        prog_dati = requests.get(f"https://api.openweathermap.org/data/2.5/forecast?q={pilseta}&appid={API_KEY}&units=metric&lang=la")
    except requests.Timeout:
        raise zino.LapaKluda("Pārsniegts laika prognozes pieprasījuma gaidīšanas laiks") from None
    except requests.ConnectionError:
        raise zino.LapaKluda("Nav savienojuma") from None
    except requests.RequestException as e:
        raise zino.LapaKluda(f"Laika prognozes pieprasījuma kļūda: {type(e).__name__}")

    if prog_dati.status_code == 200:    
        saturs = {}
        #Dabūt katrai dienai datus (kopums[{diena},{diena1},{diena2},...])
        for diena in dienas:
            #diena = (tagad + timedelta(days = i)).date()
            #print(diena)
            #print(str(prog_dati))
            teksts = dati_teksta(diena, prog_dati)
            
            saturs.update({diena: teksts})

        print(str(saturs))

        #atgriezt datus?
        return saturs #jāpārveido, tā, ka normāli izvada. mož pat arī ar izvēlni un satura izdrukāšanu? idk
    else:
        raise zino.LapaKluda(API_KLUDA.get(prog_dati.satus_code, f"Laika prognozes API kļūda: HTTP{prog_dati.status_code}"))

"""
f-cija dabut_dienas()
 kā rezultātu atgriež saraksta tipa mainīgo dienas, kas satur datetime.date objektus
"""
def dabut_dienas():
    dienas = []
    for i in range(5):
        dienas.append((tagad+timedelta(days = i)).date())
    return dienas

"""
f-cija izvelne()
 kā rezultātu atgriež lietotāja izvēlēto vērtību
 nodrošina navigācijas un izvēles iespējas vārdnīcas tipa mainīgā atlēgās ?
"""
def izvelne(sar, pub=None):
    if not sar:
        raise zino.SatursKluda("tukša izvēlne")
    index = 0

    while True:
        print(sar[index])
        if pub is not None:
            pub.publish(sar[index])

        key = getkey()

        if key == keys.RIGHT:
            index = (index+1)%len(sar)
        elif key == keys.LEFT:
            index = (index-1)%len(sar)
        elif key == keys.ENTER:
            return sar[index], index+1
        else: return

def main(pub=None):
    if not API_KEY: #pārbauda vai ir API atslēga pieejama
        raise zino.SatursKluda("Nav zināma API atslēga")

    try:
        dienas = dabut_dienas() #TODO: Kāpēc šis ir like sākumā? šo var arī darīt tik pēc vajadzības, ne?
        info = {"nosaukums": "", "saturs": "", "fakti": None, "att64": None, "avots": "lp"}
        izv, ko = izvelne(["šobrīd", "viena diena", "piecas dienas"], pub)#pārveidot saskarni uz to getkeys? lai var ar like 4 pogām visu izvēlēties?
        
        if izv is None:
            log.info("Lietotājs atcēla izvēli") #vai lietotājs nospieda neatbilstošu taustiņu?
            return None

        if ko == 1:
            info["nosaukums"] = "šobrīd"
            info["saturs"] = laiks_tagad()
        elif ko == 2:
            info["nosaukums"] = "diena"
            #diena = int(input("Ievadiet ciparu no 0 - 4 -> 0 - šodien, 4 -> aiz-aiz-parīt")) #tbh te arī var vnk bīdīšanas izvēlni uztaisīt. +ar datumiem ne "aizaizparīt"
            info["saturs"] = viena_diena(dienas)
        elif ko == 3:
            info["nosaukums"] = "5dienas"
            saturs = piecas_dienas(dienas)
            info["saturs"] = saturs
        return info
    except (zino.LapaKluda, zino.SatursKluda) as e:
        log.exception("Neizdevās iegūt laika prognoze: {e}")
        if pub is not None:
            pub.publish(PAZINO_KLUDA)
        return None

if __name__=="__main__":
    info = main()
    if info is not None:
        print(info["saturs"])
