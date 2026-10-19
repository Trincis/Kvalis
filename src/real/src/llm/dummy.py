"""
programma izveidota: 19.10.2026
Dummy (lelles) programma, kas imitē konkretizētāja programmas darbības - saņem informāciju -> izdod informāciju

Autors: Katrīna Anna Graudiņa, kg21076
"""
def main(ievads):
    #pieprasījuma satura sagatave:
        #saite uz
        #hederi
        #atver uzvednes failu
        #payload {prompts: ..., max_tok: ..., temp: ..., topp: ..., topk: ...}
    #pieprasījums
    #atgriež rezultātu
    with open("/root/Kvalis/src/real/src/llm/dummy.txt", encoding="utf-8") as f:
        txt = f.read()

    return txt
