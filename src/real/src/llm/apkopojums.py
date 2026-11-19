"""
Programma izveidota: 20.10.2026
Programma veic pieprasījumu uz hpc esošā textgen palaistā EuroLLM22B
Programma izveido modelim nosūtāmo uzvedni no uzvedne.txt teksta un padotā mainīgā (vārdnīca) vērtībām

Pēdējās izmaiņas: 17.11.2026 - komentāri

Programmas autors: Katrīna Anna Graudiņa, kg21076
"""
#TODO:
#uztaisīt, ka kods aizvieto uzvednes.txt esošos {{NOSAUKUMS}} un {{TEKSTS}} (vajadzīgs pēc tam info ievietošanai)
#
import requests
import os
import json
import llm.bildem

MODELIS = "utter-project_EuroLLM-22B-Instruct-2512-Q4_K_M.gguf"

"""
f-cija ievieto_info()
 kā rezultātu atgriež uzvednes tekstu (simbolu virkni), kas satur mainīgā info informāciju, kas nepieciešama uzvednē.
"""
def ievieto_info(uzvedne, info):
    for a, v in info.items():
        uzvedne = uzvedne.replace("{{"+a.upper()+"}}", str(v))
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
    r = requests.post(
            url="http://127.0.0.1:5000/v1/internal/model/load",
            json=payload)
    if r.status_code == 200:
        return 0
    else:
        return -1 #derētu arī pielikt dažādo kļūdu kodu uzrādīšanos...

"""
f-cija modelis_jau_ir()
 kā rezultātu atgriež True, ja EuroLLM modelis jau ir ielādēts uz servera. Pretējā gadījumā atgriež False
"""
def modelis_jau_ir(modelis=MODELIS):
    r=requests.post(url="http://127.0.0.1:5000/v1/internal/model/info")
    mm = r.json()
    if mm.get('model_name')==modelis: return True
    else: return False

#Vieta pēdiņu izņemšanai :)

"""
f-cija apkopo()
 kā rezultātu atgriež vārdnīcas tipa mainīgo, kas satur teksta valodu, nosukumu, apkopojumu, avotu
 programmas apkopojums.py galvenā f-cija
"""
def apkopo(info):
    if info["avots"] not in ("lp"):
        if not modelis_jau_ir():
            r = ielade_modeli()
            print(modelis_jau_ir())

        url = "http://127.0.0.1:5000/v1/completions"

        headers = {
                "Content-Type": "application/json"
                }

        with open("/root/Kvalis/src/real/src/llm/uzvedne.txt", encoding="utf-8") as f:
            paraugs = f.read()

        #info {"nosaukums": nos, "saturs": teksts} piem ziņu raksts
        uzvedne = ievieto_info(paraugs, info)

        payload = {
                "prompt": uzvedne,
                "max_tokens": 612,
                "temperature": 0.2,
                "top_p": 0.95,
                "top_k": 20
                }

        response = requests.post(
                url,
                headers=headers,
                json=payload
                )

        #print("Statuss:", response.status_code)
        #print("Atbilde:", response.json())

        text = response.json()["choices"][0]["text"]
        #teksts = response.text
        #text = json.loads(teksts)["content"]
        dati = json.loads(text)

        dati["apkopojums"] = sagatavo_izvadam(dati["apkopojums"])
        dati["fakti"] = sagatavo_izvadam(dati["fakti"])
        dati.update({"avots": info["avots"]})

        return dati

    elif info["avots"] in ("lp"):
        #mož kkā jāpārsauc saturs par kkādu teksts, lai tālāk arī var visu vienādi sūtīt?
        return info

    else: #kļūdas paziņojuma vieta?
        print("nepazīstu tādu")
        return -2
