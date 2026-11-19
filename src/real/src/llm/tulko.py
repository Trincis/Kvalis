"""
Programma izveidota: 11.11.2026

Programma nodrošina teksta tulkošanu uz latviešu valodu ar google translate

Pēdējās izmaiņas: 
Autors: Katrīna Anna Graudiņa, kg21076
"""
import requests
import translators as ts

"""
f-cija tulkotajs()
 kā rezultātu atgriež padotā teksta tulkojumu latviešu valodā
"""
def tulkotajs(teksts):
    tulkojums = ts.translate_text(query_text=teksts, translator="google", to_language="lv")

    print(tulkojums)
    return tulkojums

def main():
    tulkotajs("London is the capital of Great Britain")

if __name__ == "__main__":
    main()
