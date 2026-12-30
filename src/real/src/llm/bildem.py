"""
Programma izveidota 02.11.2026

Pēdējās izmaiņas: 17.11.2026 - komentāri

Autors: Katrīna Anna Graudiņa, kg21076
"""
import os
import requests
import json
import base64
import logging

import pazinojumi.zinojumi as zino

import deepl
import os


MODELIS="Qwen2.5-VL-7B-Instruct-Q4_0.gguf"
MMPROJ="mmproj-F16.gguf" #ielikt mmproj nosaukumu
IELADE_LAIKA_LIM = (5, 600) #sekundes (savienojumam, atbildei)
INFO_LAIKA_LIM = (5, 10) #sekundes
ATB_LAIKA_LIM = (5, 300) #sekundes

log = logging.getLogger("burtot.bildem")

API = os.getenv("DEEP")

"""
f-cija tulkotajs()
 kā rezultātu atgriež attēla apraksta tulkojumu latviešu valodā
"""
def tulkotajs(teksts):
    if not API:
        raise zino.LapaKluda("Nav norādīta tulkošans API atslēga")
    try:
        tulks = deepl.Translator(API)
        result = tulks.translate_text(teksts, target_lang="LV")
    except deepl.AuthorizationException as e:
        raise zino.LapaKluda("Nederīga tulkošanas API atslēga") from e
    except deepl.ConnectionException as e:
        raise zino.LapaKluda("Nav savienojuma ar tulkošanas API") from e
    except deepl.DeepLException as e:
        raise zino.LapaKluda("Neizdevās iztulkot tekstu") from e
    
    return result.text

"""
f-cija modelis_jau_ir()
 kā rezultātu atgriež True, ja Qwen-2.5-VL modelis jau ir ielādēts uz Textgen servera. Pretējā gadījumā False
"""
def modelis_jau_ir(mod):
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
    if mm.get('model_name')==mod: return True
    else: return False

"""
f-cija ielade_modeli()
 veic Qwen-2.5-VL modeļa ielādi uz Textgen servera
"""
def ielade_modeli(mod):
    payload = {"model_name": mod, "args":{"mmproj": MMPROJ}}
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
f-cija aprakstam()
 kā rezultātu atgriež padotā attēla aprakstu.
 F-cija nosūta pieprasījumu Qwen VL modelim un saņemto atbildi iztulkotu atgriež kā rezultātu.
"""
def aprakstam(att_64):
    if not att_64:
        raise zino.SatursKluda("Nav aprakstāma attēla")

    if not modelis_jau_ir(MODELIS):
        ielade_modeli(MODELIS)

    markierim = "http://127.0.0.1:5005/props"
    url = "http://127.0.0.1:5005/completions"

    try:
        with open("/root/Kvalis/src/real/src/llm/buzvedne.txt", "r") as f:
            uzved = f.read()
    except FileNotFoundError as e:
        raise zino.SatursKluda(f"Nav atrasts uzvednes fails: {e.filename}") from e
    except (OSError, UnicodeDecodeError) as e:
        raise zino.SatursKluda("Kļūda lasot uzvednes failu: {e}") from e

    try:
    #dabū markieri
        mark_info = requests.get(markierim, timeout=INFO_LAIKA_LIM)
    except requests.Tiemout as e:
        raise zino.LapaKluda ("VLM serveris (/props) pārsniedza atbildes gaidīšanas laiku") from e
    except requests.ConnectionError as e:
        raise zino.LapaKluda("Nav savienojuma ar VLM serveri (127.0.0.1:5005)") from e
    except requests.RequestException as e:
        raise zino.LapaKluda(f"Pieprasījuma kļūda: {type(e).__name__}") from e

    if mark_info.status_code != 200:
        raise zino.LapaKluda(f"Neizdevās iegūt marķier (HTTP {mark_info.status_code}): {mark_info.text[:200]}")
    
    try:
        markieris = mark_info.json()["media_marker"]
    except (KeyError, TypeError, ValueError) as e:
        raise zino.SatursKluda("Servera /props atbildē nav 'media_marker'. Vai llama serveris palaists ar --mmproj") from e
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
    
    try:
        resp = requests.post(
                url,
                #headers=headers,
                json=payload,
                timeout=ATB_LAIKA_LIM
                )
    except requests.Timeout as e:
        raise zino.LapaKluda("VLM pārsniedza atbildes sagaidīšanas laiku") from e
    except requests.ConnectionError as e:
        raise zino.LapaKluda("Nav savienojuma ar VLM serveri (127.0.0.1:5005)") from e
    except requests.RequestException as e:
        raise zino.LapaKluda(f"VLM pieprasījuma kļūda: {type(e).__name__}") from e

    if resp.status_code != 200:
        raise zino.LapaKluda(f"VLM serveris atbildēja ar HTTP {resp.status_code}: {resp.text[:200]}")

    #print("marķieris: ", markieris)
    #print("statuss: ", resp.status_code)
    #print("BODY:", resp.text[:400])

    try:
        #atbildes apstrāde
        r = json.loads(resp.text) #json()['choices'][0]['message']['content']
        #print(str(atb))
        response = str(r["content"])
    except (ValueError, KeyError, TypeError) as e:
        raise zino.SatursKluda(f"Negaidīta VLM atbilde: {resp.text[:200]}") from e
    if not resp.strip():
        raise zino.SatursKluda("VLM nav atgriezis tekstu")
    
    atbilde = tulkotajs(response)

    #atgriež rezultātu
    #print(atbilde)
    return atbilde

"""
f-cija main()
 testa f-cija sākotnēji, kad mācījos kā šo darīt
"""
def main():
    print("saņemts attēls")
    with open("/root/Kvalis/src/meginajums/src/test2.jpg", "rb") as f:
        att = f.read()

    att64 = base64.b64encode(att).decode()
    
    try:
        teksts = aprakstam(att64)
    except (zino.LapaKluda, zino.SatursKluda) as e:
        print(f"Neizdevās aprakstīt attēlu: {e}")
        return None

    #print(teksts)


if __name__ == "__main__":
    main()
