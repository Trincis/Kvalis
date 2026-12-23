"""
Programma izveidota: 11.11.2026

Programma nodrošina teksta tulkošanu uz latviešu valodu ar google translate

Pēdējās izmaiņas: 
Autors: Katrīna Anna Graudiņa, kg21076
"""
import requests
import translators as ts


#from deep_translator import GoogleTranslator
import traceback
"""
f-cija tulkotajs()
 kā rezultātu atgriež padotā teksta tulkojumu latviešu valodā
"""
def tulkotajs(teksts):
    try:
        print(f"teksta saturs: {teksts}")
        tulkojums = ts.translate_text(query_text=teksts, translator="google", to_language="lv")

        print(tulkojums)
        return tulkojums
    except Exception as e:
        print(e)


def tulkotajs2(teksts):
    print(f"teksta saturs: {teksts}")

    try:
        tulkojums = GoogleTranslator(source="auto", target="lv").translate(teksts)
    except Exception:
        traceback.print_exc()
        try:
            tulkojums = ts.translate_text(
                query_text=teksts, translator="bing", to_language="lv"
            )
        except Exception:
            traceback.print_exc()
            return None

    print(tulkojums)
    return tulkojums

def main():
    tulkotajs("London is the capital of Great Britain")

if __name__ == "__main__":
    main()
