import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

from llm import apkopojums

def test1():
    info = {"Nosaukums": "Labdarības maratonā «Dod pieci!» saziedoti 602 379 eiro ", 
    "Saturs": "Ceturtdien, 17. decembrī, noslēdzās Latvijas Sabiedriskā medija (LSM) labdarības maratons 'Dod pieci!', kurā saziedoti 602 379  eiro, kas palīdzēs apmaksāt palīdzību cilvēkiem ar īpaši augstu paškaitējuma vai pašnāvības risku.Stikla studijā pagājušas piepildītas sešas diennaktis – uzklausīti aizkustinoši ziedotāju stāsti, nozares ekspertu viedokļi, tēmas viesu pieredze, kā arī visdažādāko žanru skaņdarbi. Visi labdarības maratonā saziedotie līdzekļi tiks novirzīti Ziedot.lv, lai sniegtu pierādījumos balstītus palīdzības mehānismus cilvēkiem pēc pašnāvības mēģinājuma un cilvēkiem ar augstu paškaitējuma vai pašnāvības risku. Jau tagad pie Ziedot.lv vēršas cilvēki ar lielu cerību saņemt palīdzību, jo paši ilgtermiņā nespēj segt terapijas izmaksas. Pieteikties atbalstam iespējams interneta vietnē Ziedot.lv. Aktīvi interesējas arī par to, kā atbalstīt krīzē nonākušus tuviniekus, savukārt cilvēki, kuri paši piedzīvojuši paškaitējumu vai pašnāvības mēģinājumu, vēlas noskaidrot, kā saņemt nepieciešamo atbalstu. Daudzi atzīst, ka dzirdētais un uzzinātais sniedz vērtīgu informāciju, iedrošina un palīdz justies sadzirdētiem.", 
"avots": "lsm"}
    apkopots = apkopojums.apkopo(info)
    print(apkopots["apkopojums"])
