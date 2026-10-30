import os
import requests
import json
import apkopojums

MODELIS="Qwen2.5-VL-7B-Instruct-Q4_0.gguf"

def aprakstam():
    if not apkopojums.modelis_jau_ir(MODELIS):
        apkopojums.ielade_modeli(MODELIS)

    #sagatavo uzvedni ar attēla saiti(?)
    with open("/root/Kvalis/src/real/src/llm/buzvedne.txt", encoding="utf-8") as f:
        paraugs = f.read()

    #sagatavo uzvedni ar attēla saiti(?)
    uzvedne = apkopojums.ievieto_info(uzvedne, info)
    #pieprasījums!
    #atbildes apstrāde
    #atgriež rezultātu
