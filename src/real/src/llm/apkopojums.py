"""
Programma izveidota: 20.10.2026
Programma veic pieprasījumu uz hpc esošā textgen palaistā EuroLLM22B
Programma izveido modelim nosūtāmo uzvedni no uzvedne.txt teksta un padotā mainīgā (vārdnīca) vērtībām

Pēdējās izmaiņas: 21.12.2026 - kļūdu labojums

Programmas autors: Katrīna Anna Graudiņa, kg21076
"""

import requests
import os
import json
import logging

"""
import sys
sys.path.insert(0, "../pazinojumi")

import zinojumi as zino
"""
import pazinojumi.zinojumi as zino

MODELIS = "utter-project_EuroLLM-22B-Instruct-2512-Q4_K_M.gguf"
IELADE_LAIKA_LIM = (5, 600) #sekundes (savienojumam, atbildei)
INFO_LAIKA_LIM = (5, 10) #sekundes
ATB_LAIKA_LIM = (5, 300) #sekundes

log = logging.Logger("burtot.apkopojums")

"""
f-cija ievieto_info()
 kā rezultātu atgriež uzvednes tekstu (simbolu virkni), kas satur mainīgā info informāciju, kas nepieciešama uzvednē.
"""
def ievieto_info(uzvedne, info):
    for a, v in info.items():
        uzvedne = uzvedne.replace("{{"+a.upper()+"}}", str(v))
        #TODO: pārbaudīt vai ir vēl kādas {{***}} palikušas
        #ja palikušas - satura, kļūda, ka kkas nav aizvietots/aizpildīts
    return uzvedne

"""
f-cija sagatavo_izvadam()
 kā rezultātu atgriež uz robotplaukstas izvadāmu tekstu (simbolu virkni).
 F-cija tekstam pievieno iekavas, kas norāda uz skaitļu sākumu '(' un beigām ')'
"""
def sagatavo_izvadam(teksts):#vajadzīgs lai norādītu, ka mainās no skaitļiem uz burtiem izvads. Daži burti pārklājas ar cipariem pēc to formas
    start = 0
    saturs = ""
    for idx, c in enumerate(teksts):
        if c.isnumeric() and not start:
            start = idx+1
            saturs += "(" + c
            idx+=1
        elif not c.isnumeric() and start and not c in (".", ",", " "):
            saturs += ")" + c
            start = 0
        else:
            saturs += c

    return saturs

"""
f-cija ielade_modeli()
 veic EuroLLM modeļa ielādi uz Textgen servera
"""
def ielade_modeli(modelis=MODELIS):
    payload = {"model_name": modelis}
    try:
        r = requests.post(
                url="http://127.0.0.1:5000/v1/internal/model/load",
                json=payload,
                timeout=IELADE_LAIKA_LIM)
    except requests.Timeout as e:
        raise zino.LapaKluda("Modeļa ielāde pārsniedza maksimālo gaidīšanas laiku") from e
    except requests.ConnectionError as e:
        raise zino.LapaKluda("Nav savienojuma ar Textgen serveri (127.0.0.1:5000)") from e
    except requests.RequestException as e:
        raise zino.LapaKluda(f"Modeļa ielādes pieprasījuma kļūda: {type(e).__name__}") from e
        
    if r.status_code == 200:
        return 0
    else:
        raise zino.LapaKluda(f"Modeļa ielāde neizdevās (HTTP {r.status_code}): {r.text[:200]})")

"""
f-cija modelis_jau_ir()
 kā rezultātu atgriež True, ja EuroLLM modelis jau ir ielādēts uz servera. Pretējā gadījumā atgriež False
"""
def modelis_jau_ir(modelis=MODELIS):
    try:
        r=requests.get(url="http://127.0.0.1:5000/v1/internal/model/info", timeout=INFO_LAIKA_LIM)
    except requests.TimeoutError as e:
        raise zino.LapaKluda("Textgen neatbild uz pieprasījumu par esošo modeli") from e
    except requests.ConnectionError as e:
        raise zino.LapaKluda("Nav savienojuma ar Textgen serveri (127.0.0.1:5000)") from e
    except requests.RequestException as e:
        raise zino.LapaKluda(f"Pieprasījuma kļūda: {type(e).__name__}") from e

    if r.status_code != 200:
        raise zino.LapaKluda(f"Neizdevās iegūt modeļa informāciju (HTTP {r.status_code}): {r.text[:200]})")
    
    try:
        mm = r.json()
        if not isinstance(mm, dict):
            raise ValueError("Atbilde nav vārdnīcas tipa mainīgais")
    except ValueError as e:
        raise zino.SatursKluda("Textgen atbilde par esošo modeli nav derīga") from e
    if mm.get('model_name')==modelis: return True
    else: return False

#Vieta pēdiņu izņemšanai :)

"""
f-cija apkopo()
 kā rezultātu atgriež vārdnīcas tipa mainīgo, kas satur teksta valodu, nosukumu, apkopojumu, avotu
 programmas apkopojums.py galvenā f-cija
"""
def apkopo(info):
    if not isinstance(info, dict) or "avots" not in info:
        raise zino.SatursKluda("LLM padotā informācija nav korekta")
    
    if info["avots"] not in ("lp"):
        if not modelis_jau_ir():
            r = ielade_modeli()
            ir_ielad = modelis_jau_ir()
            print(ir_ielad)
            if not ir_ielad:
                log.warning(f"Nepareizais modelis pēc modeļa {MODELIS} ielādes")

        url = "http://127.0.0.1:5000/v1/completions"

        headers = {
                "Content-Type": "application/json"
                }

        try:
            with open("/root/Kvalis/src/real/src/llm/uzvedne.txt", encoding="utf-8") as f:
                paraugs = f.read()
        except FileNotFoundError as e:
            raise zino.SatursKluda(f"Nav atrasts uzvednes fails: {e.filename}") from e
        except (OSError, UnicodeDecodeError) as e:
            raise zino.SatursKluda(f"Kļūda lasot uzvednes failu: {e}") from e

        info["saturs"] = info["saturs"].replace('"', "") #izņem pēdiņas, lai nebojātu LLM atbildi
        #print(info["saturs"])
        #info {"nosaukums": nos, "saturs": teksts} piem ziņu raksts
        uzvedne = ievieto_info(paraugs, info)

        payload = {
                "prompt": uzvedne,
                "max_tokens": 612,
                "temperature": 0.2,
                "top_p": 0.95,
                "top_k": 20
                }
        
        try:
            response = requests.post(
                    url,
                    headers=headers,
                    json=payload,
                    timeout=ATB_LAIKA_LIM
                    )
        except requests.TimeoutError as e:
            raise zino.LapaKluda("LLM neatbildēja noteiktajā laikā") from e
        except requests.ConnectionError as e:
            raise zino.LapaKluda("Nac savienojuma ar Textgen serveri (127.0.0.1:5000)") from e
        except requests.RequestException as e:
            raise zino.LapaKluda(f"Pieprasījuma kļūda: {type(e).__name__}") from e

        if response.status_code != 200:
            raise zino.LapaKluda(f"LLM serveris atbildēja ar HTTP {response.status_code}: {response.text[:200]}")
        #print("Statuss:", response.status_code)
        #print("Atbilde:", response.json())

        try:
            text = response.json()["choices"][0]["text"]
        except (KeyError, IndexError, TypeError, ValueError) as e:
            raise zino.SatursKluda(f"Nedīta LLM atbilde: {response.text[:200]}") from e
        #teksts = response.text
        #text = json.loads(teksts)["content"]
        try:
            dati = json.loads(text)
        except json.JSONDecodeError as e:
            raise zino.SatursKluda(f"LLM atbilde nav derīgs JSON {text[:200]}") from e

        try:
            dati["apkopojums"] = sagatavo_izvadam(dati["apkopojums"])
            dati["fakti"] = sagatavo_izvadam(dati["fakti"])
        except (KeyError,TypeError) as e:
            raise zino.SatursKluda(f"LLM JSON trūkst lauka vai tas ir nekorekts (){e!r}") from e
        dati.update({"avots": info["avots"]})

        return dati

    elif info["avots"] in ("lp"):
        #mož kkā jāpārsauc saturs par kkādu teksts, lai tālāk arī var visu vienādi sūtīt?
        return info

    else: #kļūdas paziņojuma vieta?
        print("nepazīstu tādu")
        return -2

if __name__=="__main__":
    info = {"Nosaukums": "Labdarības maratonā «Dod pieci!» saziedoti 602 379 eiro ",
    "Saturs": "Ceturtdien, 17. decembrī, noslēdzās Latvijas Sabiedriskā medija (LSM) labdarības maratons 'Dod pieci!', kurā saziedoti 602 379  eiro, kas palīdzēs apmaksāt palīdzību cilvēkiem ar īpaši augstu paškaitējuma vai pašnāvības risku.Stikla studijā pagājušas piepildītas sešas diennaktis – uzklausīti aizkustinoši ziedotāju stāsti, nozares ekspertu viedokļi, tēmas viesu pieredze, kā arī visdažādāko žanru skaņdarbi. Visi labdarības maratonā saziedotie līdzekļi tiks novirzīti Ziedot.lv, lai sniegtu pierādījumos balstītus palīdzības mehānismus cilvēkiem pēc pašnāvības mēģinājuma un cilvēkiem ar augstu paškaitējuma vai pašnāvības risku. Jau tagad pie Ziedot.lv vēršas cilvēki ar lielu cerību saņemt palīdzību, jo paši ilgtermiņā nespēj segt terapijas izmaksas. Pieteikties atbalstam iespējams interneta vietnē Ziedot.lv. Aktīvi interesējas arī par to, kā atbalstīt krīzē nonākušus tuviniekus, savukārt cilvēki, kuri paši piedzīvojuši paškaitējumu vai pašnāvības mēģinājumu, vēlas noskaidrot, kā saņemt nepieciešamo atbalstu. Daudzi atzīst, ka dzirdētais un uzzinātais sniedz vērtīgu informāciju, iedrošina un palīdz justies sadzirdētiem.",
"avots": "lsm"}
    apkopots = apkopo(info)
    print(apkopots["apkopojums"])
