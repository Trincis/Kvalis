"""
Programma izveidota 02.11.2026

Pēdējās izmaiņas: 11.11.2026 - Dabūju, ka qwen ir redzīgs. Pielaboju kodu, lai apstrādā attēlu baidus, kas iekodēti base64. Pievienoju arī tulkošanu.
Autors: Katrīna Anna Graudiņa, kg21076
"""
import os
import requests
import json
import base64
from llm import tulko


MODELIS="Qwen2.5-VL-7B-Instruct-Q4_0.gguf"
MMPROJ="mmproj-F16.gguf" #ielikt mmproj nosaukumu

def modelis_jau_ir(mod):
    r=requests.post(url="http://127.0.0.1:5000/v1/internal/model/info")
    mm = r.json()
    if mm.get('model_name')==mod: return True
    else: return False

def ielade_modeli(mod):
    payload = {"model_name": mod, "args":{"mmproj": MMPROJ}}
    r = requests.post(
            url="http://127.0.0.1:5000/v1/internal/model/load",
            json=payload)
    if r.status_code == 200:
        return 0
    else:
        return -1 #derētu arī pielikt dažādo kļūdu kodu uzrādīšanos...

def aprakstam(att_64):
    if not modelis_jau_ir(MODELIS):
        ielade_modeli(MODELIS)

    markierim = "http://127.0.0.1:5005/props"
    url = "http://127.0.0.1:5005/completions"

    with open("/root/Kvalis/src/real/src/llm/buzvedne.txt", "r") as f:
        uzved = f.read()

    #dabū markieri
    markieris = requests.get(markierim).json()["media_marker"]
    #ievietot uzvednē markieri
    prompt = uzved.replace("{{MARKER}}", markieris)

    #pieprasījums!
    headers = {
                "User-Agent": "Mozilla/5.0"
                }

    payload = {
                "prompt": {
                    "prompt_string": prompt,
                    "multimodal_data": att_64
                    },
                "max_tokens": 512,
                "temperature": 0.2,
                "top_p": 0.95,
                "top_k": 20
                }
    
    resp = requests.post(
            url,
            #headers=headers,
            json=payload
            )

    #print("marķieris: ", markieris)
    #print("statuss: ", resp.status_code)
    #print("BODY:", resp.text[:400])

    #atbildes apstrāde
    r = json.loads(resp.text) #json()['choices'][0]['message']['content']
    #print(str(atb))
    response = str(r["content"])

    atbilde = tulko.tulkotajs(response)

    #atgriež rezultātu
    print(atbilde)
    return atbilde

def main():
    with open("/root/Kvalis/src/meginajums/src/test2.jpg", "rb") as f:
        att = f.read()

    att64 = base64.b64encode(att).decode()
    
    teksts = aprakstam(att64)

    #print(teksts)


if __name__ == "__main__":
    main()
