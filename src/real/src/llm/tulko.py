"""
Programma izveidota: 11.11.2026

Programma nodrošina teksta tulkošanu uz latviešu valodu ar google translate

Pēdējās izmaiņas:
Autors: Katrīna Anna Graudiņa, kg21076
"""
import requests
import translators as ts

def tulko(teksts):
    uzvedne = (
            "<|im_start|>system\n"
            "Tu esi lielisks tulkotājs no jebkuras valodas uz latviešu\n"
            "Tev tiek padots teksts un tu to tulko uz latviešu valodu\n"
            "<|im_end|>\n"
            "<|im_start|>user\n"
            f"{teksts}<|im_end|>\n"
            "<|im_start|>assistant\n"
            ) 
    payload = {
            "prompt": uzvedne,
            "max_tokens": int(len(teksts)),
            "temperature": 0
            }

    r = requests.post("http://127.0.0.1:5000/v1/completions", json=payload)

    tulkojums = r.json()["choices"][0]["text"]

    print(tulkojums)


def tulkotajs(teksts):
    tulkojums = ts.translate_text(query_text=teksts, translator="google", to_language="lv")

    print(tulkojums)
    return tulkojums

def main():
    tulkotajs("London is the capital of Great Britain")

if __name__ == "__main__":
    main()
