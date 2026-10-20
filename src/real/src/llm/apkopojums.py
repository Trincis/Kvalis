#TODO:
#uztaisīt, ka kods aizvieto uzvednes.txt esošos {{NOSAUKUMS}} un {{TEKSTS}} (vajadzīgs pēc tam info ievietošanai)
#
import requests
import os
import json

def ievieto_info(uzvedne, info):
    for a, v in info.items():
        uzvedne = uzvedne.replace("{{"+a.upper()+"}}", str(v))
    return uzvedne

def apkopo(info):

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

        return saisin

    elif info["avots"] in ("lp"):
        return info["saturs"]

    else:
        print("nepazīstu tādu")
        return -2
