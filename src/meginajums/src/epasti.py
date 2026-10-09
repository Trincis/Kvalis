"""
22.09.2026
Programma nodrošina epasta piekļuvi caur Google API.
Lietotājs pieslēdzoties izvēlas vai vēlas lasīt, vai rakstit vēstules
Lasīšana notiek šķirstot vēstuļu nosaukumus un izvēloties vēlamo. Kad izvēle veikta, tad tiek izvadīts vēstules saturs.
TODO:
    iespēja atbildēt
    meklēšana
    šķirošana
    lasīt pēc noteiktas birkas (Label) arī melnrakstus

Rakstīšana notiek lietotājam prasot ievadīt saņēmēja epastu, tēmu un tad jau vēstules saturu. Tad jānospiež '1', lai sūtītu, '2', lai atmestu, BACK poga, lai saglabātu kā melnrakstu

TODO:
    pārvietošanās rakstīšanas laikā
    izvēle rediģēšanai pēc lasīšanas

Autors: Katrīna Anna Graudiņa

pēdējais jauninājums: 23.09.2026
"""

import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from email.message import EmailMessage

from getkey import getkey, keys
import base64

#from kustibas.zimes import Tveriens

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]#var lasīt un rakstīt. šis ir restricted lauks
#t = Tveriens()

def pieslegsanas():    
    global creds
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first time.
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
        #ja nav derīgu pieslēgšanās datu, tad ļauj lietotājam pieslēgties
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        #saglabā pieslēgšanās datus nākamajai lietošanai
        with open("token.json", "w") as token:
            token.write(creds.to_json())

"""
filtracija()
 kā rezultātu atgriež meklēšanas parametrus savienotus vienā teksta pavedienā
"""
def filtracija():
    #kāda veida parametrs? Lai pievienotu "from:" vai kādus citus parametru šitos te... štruntiņus


"""
vestulu_saraksts()
 kā rezultātu atgriež sarakstu ar vārdnīcā sakārtotiem epasta vēstuļu datiem - vēstules id, tēma un sūtītājs
"""
def vestulu_saraksts(service, mekle='', birka=''):
    res = service.users().messages().list(userId="me", q=mekle, labelIds=birka).execute()
    vestules = res.get("messages", [])

    dati = []

    for v in vestules:
        msg = service.users().messages().get(
                userId="me", id=v["id"], format="metadata",
                metadataHeaders=["Subject", "From"]
                ).execute()
        headers = msg["payload"]["headers"]
        temas = []
        sutitaji = []
        for h in headers:
            if h["name"] == "Subject":
                temas.append(h["value"])
            elif h["name"] == "From":
                sutitaji.append(h["value"])

        dati.append({"id": v["id"], "tēma": temas, "sūtītājs": sutitaji})
        
    return dati

def lasit_izvelne(service, vestules):
    index = 0
    mode = "tēma"
    while True: #man no šī kkā jāvar iziet atpakaļ uz izvēlni vai rakstīšanu uzreiz
        if mode == "tēma":
            print(f"{vestules[index]['sūtītājs']} - {vestules[index]['tēma']}")
            #teksts = str(vestules[index]['sūtītājs'])+" - "+str(vestules[index]['tēma'])
            #t.burtosana_async(teksts)

        key = getkey()
        match key:
            case keys.RIGHT:
                mode = "tēma"
                index = (index-1)%len(vestules)
            case keys.LEFT:
                mode = "tēma"
                index = (index+1)%len(vestules)
            case keys.ENTER if mode == "tēma":
                mode = "saturs"
                #lasa saturu
                saturs = dabut_saturu(service, vestules[index]["id"])
                print(saturs)
            case _:
                print("izeja")
                return

"""
dabut_saturu(vid)
 kā rezultātu atgriež epasta vēstules saturu/ķermeni
 funkcijā ir iekļauta iekšējā funkcija, kas atrod satura daļas un atkodē tās no base64
"""
def dabut_saturu(service, vid):
    msg = service.users().messages().get(
            userId="me", id=vid, format="full"
            ).execute()

    payload = msg["payload"]

    def dabut_tekstu(dala): #atrod satura daļas un atkodē tās no base64
        if dala.get("mimeType") == "text/plain" and "data" in dala.get("body", {}):
            return base64.urlsafe_b64decode(dala["body"]["data"]).decode("utf-8", errors="replace")
        for apaksdala in dala.get("parts", []):
            teksts = dabut_tekstu(apaksdala)
            if teksts:
                return teksts
        return None

    saturs = dabut_tekstu(payload)
    return saturs or "(vienkāršs teksts nav atrasts)"

def rakstit_vestuli(service):

    vestule = EmailMessage()

    vestule["To"] = input("Ievadiet saņēmēja epastu: ")
    vestule["Subject"] = input("Ievadiet vēstules tēmu: ")

    es = service.users().getProfile(userId="me").execute()

    vestule["From"] = es["emailAddress"]

    saturs = input("Ievadiet vēstules saturu: ") #TODO padarīt interaktīvu - var pārvietoties un kkā nodrošina sapratni kur atrodas
    #pārvietošanās rakstītajā?

    ko = input("Vai nolasīt visu? '1' Jā, '2' Nē")

    #Rakstītā pārbaude?
    if ko == '1':
        print(f"Saņēmējs: ", vestule["To"])
        print(f"Tēma: ", vestule["Subject"])
        print(f"Saturs: ", saturs)
        
        #iespēja rediģēt
    
    vestule.set_content(saturs)

    return vestule

def sutit_vestuli(service, vestule):
    iekodeta_vestule = base64.urlsafe_b64encode(vestule.as_bytes()).decode()

    izveidot_vestuli = {"raw": iekodeta_vestule}

    sutam_vestuli = service.users().messages().send(userId="me", body=izveidot_vestuli).execute()
    if sutam_vestuli["id"]:
        print("darīts")
    else:
        print("Vēstule nenosūtījās. Mēģini vēlreiz")
        #dot iespēju mēģināt vēlreiz?
    return

def saglabat_melnrakstu(service, vestule):
    iekodeta_vestule = base64.urlsafe_b64encode(vestule.as_bytes()).decode()

    izveidot_vestuli = {"message": {"raw": iekodeta_vestule}}

    melnraksts = service.users().drafts().create(userId="me", body=izveidot_vestuli).execute()
    if melnraksts["id"]:
        print("darīts")
    else:
        print("kaut kas nogāja greizi. mēģini vēlreiz")
        #iespēja darīt vēlreiz?
    return

def main():
    #Pieslēgšanās/autorizācija
    pieslegsanas()

    try:
        service = build("gmail", "v1", credentials = creds)
        #lasīt vai rakstīt? (vai iziet)
        k = '1'
        while k in ['1', '2']:
            k = input("Ievadiet '1', lai lasītu epastus, '2', lai rakstītu epastu. spiediet jebko citu, lai izietu ")
        #Lasīšana:
            if k == '1':
                #dabū vēstuļu tēmu sarakstu
                vestules = vestulu_saraksts(service)
                if not vestules:
                    print("Nav vēstuļu")
                    #atgriežas uz lasīt/rakstīt izvēli
                #šķirsta/izvēlas
                else:
                    lasit_izvelne(service, vestules)

                    #iespēja atgriezties/atbildēt

            #Rakstīšana/Sūtīšana:
            elif k == '2':
                vestule = rakstit_vestuli(service)

                ko = input("Izvēlieties: 1 sūtīt, 2 saglabāt kā melnrakstu, 3 atmest")

                #sūtīt/nesūtīt izvēle
                match ko:
                    case '1':
                        sutit_vestuli(service, vestule)
                    case '2':
                        saglabat_melnrakstu(service, vestule)
                    case '3':
                        del vestule
   
    except HttpError as error:
        #TODO apstrādāt Gmail API kļūdas
        print(f"Notika kļūda: {error}")

if __name__ == "__main__":
    main()


