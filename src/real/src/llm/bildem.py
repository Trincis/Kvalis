import os
import requests
import json
from llm import apkopojums

MODELIS="Qwen2.5-VL-7B-Instruct-Q4_0.gguf"

def aprakstam(att):
    if not apkopojums.modelis_jau_ir(MODELIS):
        apkopojums.ielade_modeli(MODELIS)

    url = "http://127.0.0.1:5000/v1/chat/completions"
    #sagatavo uzvedni ar attēla saiti(?)
    with open("/root/Kvalis/src/real/src/llm/buzvedne.txt", encoding="utf-8") as f:
        paraugs = f.read()

    #sagatavo uzvedni ar attēla saiti(?)
    paraugs = paraugs.replace("{{ATT}}", att)
    uzvedne = paraugs.splitlines()
    #pieprasījums!
    headers = {
                "Content-Type": "application/json"
                }

    payload = {
                "messages": uzvedne,
                "max_tokens": 512,
                "temperature": 1,
                "top_p": 0.95,
                "top_k": 20
                }
    
    atbilde = requests.post(
            url,
            headers=headers,
            json=payload
            )
    #atbildes apstrāde

    #atgriež rezultātu
    print(atbilde)
    return atbilde

def main():
    url = "https://static.lsm.lv/media/2025/03/large/1/pxmj.jpg"
    
    teksts = aprakstam(url)

    print(teksts)
