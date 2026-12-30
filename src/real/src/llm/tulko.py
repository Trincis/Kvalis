"""
Programma izveidota: 11.11.2026

Programma nodrošina teksta tulkošanu uz latviešu valodu ar google translate

Pēdējās izmaiņas: 
Autors: Katrīna Anna Graudiņa, kg21076
"""
import requests
import translators as ts


from deep_translator import GoogleTranslator, MyMemoryTranslator
import traceback

import deepl
import os

import pazinojumi.zinojumi as zino

API = os.getenv("DEEP")
"""
f-cija tulkotajs()
 kā rezultātu atgriež padotā teksta tulkojumu latviešu valodā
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

def tulkotajs2(teksts):
    try:
        print(f"teksta saturs: {teksts}")
        tulkojums = ts.translate_text(query_text=teksts, translator="google", to_language="lv")

        print(tulkojums)
        return tulkojums
    except Exception as e:
        print(e)


def tulkotajs3(teksts):
    print(f"teksta saturs: {teksts}")

    try:
        return GoogleTranslator(source="auto", target="lv").translate(teksts)
    except Exception as e:
        print(f"Googles kļūda: {e}")
    try:
        return MyMemoryTranslator(source="en-GB", target="lv-LV").translate(teksts)
    except Exception as e:
        print(f"MyMemory kļūda: {e}")
        return None

    print(tulkojums)
    return tulkojums

def main():
    tulkotajs("London is the capital of Great Britain")

if __name__ == "__main__":
    main()
