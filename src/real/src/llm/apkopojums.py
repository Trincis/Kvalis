"""
Programma izveidota: 20.10.2026
Programma veic pieprasījumu uz hpc esošā textgen palaistā EuroLLM22B
Programma izveido modelim nosūtāmo uzvedni no uzvedne.txt teksta un padotā mainīgā (vārdnīca) vērtībām

Pēdējās izmaiņas: 21.10.2026 - izveidoju funkciju, kas ievieto iekavas pirms un pēc skaitļiem, kas pierakstīti ar cipariem.
Programmas autors: Katrīna Anna Graudiņa, kg21076
"""
#TODO:
#uztaisīt, ka kods aizvieto uzvednes.txt esošos {{NOSAUKUMS}} un {{TEKSTS}} (vajadzīgs pēc tam info ievietošanai)
#
import requests
import os
import json

MODELIS = "utter-project_EuroLLM-22B-Instruct-2512-Q4_K_M.gguf"

def ievieto_info(uzvedne, info):
    for a, v in info.items():
        uzvedne = uzvedne.replace("{{"+a.upper()+"}}", str(v))
    return uzvedne

def sagatavo_izvadam(teksts):#vajadzīgs lai norādītu, ka mainās no skaitļiem uz burtiem izvads. Daži burti pārklājas ar cipariem pēc to formas
    start = 0
    saturs = ""
    for idx, c in enumerate(teksts):
        if c.isnumeric() and not start:
            start = idx+1
            saturs += "(" + c
            idx+=1
        elif not c.isnumeric() and start and not c==".":
            saturs += ")"
            start = 0
        else:
            saturs += c

    return saturs

def ielade_modeli(modelis=MODELIS):
    payload = {"model_name": modelis}
    r = requests.post(
            url="http://127.0.0.1:5000/v1/internal/model/load",
            json=payload)
    if r.status_code == 200:
        return 0
    else:
        return -1 #derētu arī pielikt dažādo kļūdu kodu uzrādīšanos...

def modelis_jau_ir(modelis=MODELIS):
    r=requests.post(url="http://127.0.0.1:5000/v1/internal/model/info")
    mm = r.json()
    if mm.get('model_name')==modelis: return 1
    else: return -1

def apkopo(info):
    if not modelis_jau_ir():
        ielade_modeli()

    if info["avots"] not in ("lp"):
        url = os.getenv("LLM_URL")

        headers = {
                "Content-Type": "application/json"
                }

        with open("/root/Kvalis/src/real/src/llm/uzvedne.txt", encoding="utf-8") as f:
            paraugs = f.read()

        #info {"nosaukums": nos, "saturs": teksts} piem ziņu raksts
        uzvedne = ievieto_info(paraugs, info)

        payload = {
                "prompt": uzvedne,
                "max_tokens": 512,
                "temperature": 0.2,
                "top_p": 0.95,
                "top_k": 20
                }

        response = requests.post(
                url,
                headers=headers,
                json=payload
                )

        print("Statuss:", response.status_code)
        print("Atbilde:", response.json())

        text = response.json()["choices"][0]["text"]
        dati = json.loads(text)
        saisin = dati["apkopojums"]

        return sagatavo_izvadam(saisin) #gan jau būs jāatgriež ne vnk saturs, bet arī fakti, lai tos var apskatīt, ja grib (+koda rindiņas)

    elif info["avots"] in ("lp"):
        return info["saturs"]

    else:
        print("nepazīstu tādu")
        return -2
