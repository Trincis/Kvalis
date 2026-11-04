"""
Programma izveidota 02.11.2026

Pēdējās izmaiņas: 03.11.2026 - mēģinu dabūt, ka qwen redz attēlu. Lkm saiti sūtot pa api viņš nevar to atvērt un bez playwright nevar dabūt tagad to saites saturu
Autors: Katrīna Anna Graudiņa, kg21076
"""
#TODO:
#   ielikt to mmproj nosaukumu

import os
import requests
import json
import base64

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

def aprakstam(nos, att):
    if not modelis_jau_ir(MODELIS):
        ielade_modeli(MODELIS)

    url = "http://127.0.0.1:5000/v1/chat/completions"
    #sagatavo uzvedni ar attēla saiti(?)
    #with open("/root/Kvalis/src/real/src/llm/buzvedne.txt", encoding="utf-8") as f:
    #    paraugs = f.read()

    #sagatavo uzvedni ar attēla saiti(?)
    #uzvedne = paraugs.replace("{{ATT}}", att)
    #uzvedne = paraugs.splitlines()

    #pieprasījums!
    headers = {
                "Content-Type": "application/json"
                }

    zinojums = [
            {
                "role": "system",
                "content":  "You are a helpful assistant. You receive context and image link, analyze images and provide captions.The captions are concise and factual, as if for a blind person. As much specificity as you can." #[
                    #{"type": "text", "text": "You are a helpful assistant. You receive an image url, analyze images and provide captions.The captions are concise and factual, as if for a blind person. As much specificity as you can."}
                    #]
            },
            {
                "role": "user",
                "content": f"context: {nos}, image link: {att}" #[
                    #{"type": "image", "image": att}
                    #]
            }
            ]

    payload = {
                "messages": zinojums,
                "max_tokens": 512,
                "temperature": 0.2,
                "top_p": 0.95,
                "top_k": 20
                }
    
    resp = requests.post(
            url,
            headers=headers,
            json=payload
            )

    #atbildes apstrāde
    atbilde = resp.json()['choices'][0]['message']['content']
    #atgriež rezultātu
    print(atbilde)
    return atbilde

def main():
    url = "https://static.lsm.lv/media/2025/03/large/1/pxmj.jpg"
    
    teksts = aprakstam(url)

    #print(teksts)


if __name__ == "__main__":
    main()
