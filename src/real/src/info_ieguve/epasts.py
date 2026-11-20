"""
Programma izveidota 26.10.2026

Programma izgūst Gmail epasta vēstules ar Gmail API
Sobrīt šo programmu izmantot var tikai ar 2 epastiem, kas ir norādīti Google Workspace kā testēšanas epasti ?

Pēdējās izmaiņas: 20.11.2026 - mēģinājums sataisīt pielikumu iegūšanu. ne pārāk veiksmīgs
TODO:
    sataisīt, lai kods vispār kko atgriež.

Autors: Katrīna Anna Graudiņa, kg21076
"""
import os.path
import base64
from getkey import getkey, keys

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from email.message import EmailMessage

from std_msgs.msg import String
import rospy

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]#var tikai lasīt

"""
f-cija pieslegsanas
nodrošina piesllēgšanos gmail sistēmai
ja iepriekš jau ir veikta autorizācija un ir sistēmas piešķirtais žetons(token.json), tad papildus autorizācija nav jāveic.
ja šī ir pirmreizēja autorizācija, tad tiek atvērts logs vai izvadīta saite, kura ved uz Gmail pieslēgšanās lapu, kur jāievada savi Gmail pieslēgšanās dati
"""
def pieslegsanas():
    global creds
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("/root/Kvalis/src/real/src/info_ieguve/credentials.json", SCOPES)
            creds = flow.run_local_server(port=8080, open_browser=False)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

"""
f-cija vestulu_saraksts()
 kā rezultātu atgriež saraksta tipa mainīgo, kas sastāv no vārdnīcas tipa mainīgajiem, kas satur vēstules id, tēmu un sūtītāju
"""
def vestulu_saraksts(service, mekle='', birka='INBOX'):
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

"""
f-cija izvelne()
 kā rezultātu atgriež vārdnīcas tipa mainīgo info, kas satur vēstules tēmu, saturu un avota marķējumu 'ep'
 nodrošina navigācijas un izvēles iespējas vārdnīcas tipa mainīgā atlēgās ?
"""
def izvelne(service, vestules, pub):
    index = 0

    while True:

        print(f"{vestules[index]['sūtītājs']} - {vestules[index]['tēma']}")
        pub.publish(f"{vestules[index]['sūtītājs']} - {vestules[index]['tēma']}")

        key = getkey()
        if key == keys.LEFT:
            index = (index-1)%len(vestules)
        elif key == keys.RIGHT:
            index = (index+1)%len(vestules)
        elif key == keys.ENTER:
            saturs = dabut_saturu(service, vestules[index]["id"])
            att64 = iegust_pielikumus(service, vestules[index]["id"])
            return {"nosaukums": vestules[index]['tēma'], "saturs": saturs, "att64": att64, "avots": "ep"}
        else:
            print("izgāja")#kkā mož loggot šo, bet ne izvadīt uz ekrāna?
            return 0

"""
f-cija dalas(payload)
 kā rezultātu atgriež vēstules daļas, katru atsevišķi
"""
def dalas(payload):
    yield payload
    for dala in payload.get("parts", []):
        yield from dalas(dala)

"""
f-cija iegust_pielikumus(vid, user_id)
 kā rezultātu atgriež vēstules, kas padota ar mainīgo vid, pielikumu sarakstu.
 Pielikumi tiek saglabāti saraksta mainīgajā
"""
def iegust_pielikumus(service, vid, user_id="me"):
    vestule = service.users().messages().get(
            userId=user_id, id=vid, format="full"
            ).execute()

    att64 = []

    for dala in dalas(vestule["payload"]):
        kermenis = dala["body"]
        if "attachmentId" in kermenis:
            attels = service.users().messagess().attachements().get(
                    userid=user_id, messageid=vid, id=kermenisp["attachment"]
                    ).execute()
            dati = attels["data"]
        else:
            dati = kermenis.get("data") #mazs fails far būt epasta ķermenī
            if not dati:
                continue

        baiti = base64.urlsafe_b64decode(dati)
        attels64 = base64.b64encode(baiti).decode("ascii")
        att64.append(attels64)

    return att64

"""
f-cija dabut_saturu()
 kā rezultātu atgriež vēstules, kas atbilst padotās vid identifikācijai, saturu
"""
def dabut_saturu(service, vid):
    msg = service.users().messages().get(
            userId="me", id=vid, format="full"
            ).execute()

    payload = msg["payload"]

    def dabut_tekstu(dala): #atrod satura daļas un atkodē tās no base64
        if dala.get("mimeType") == "text/plain" or dala.get("mimeType") == "text/html" and "data" in dala.get("body", {}):
            return base64.urlsafe_b64decode(dala["body"]["data"]).decode("utf-8", errors="replace")
        for apaksa in dala.get("parts", []):
            teksts = dabut_tekstu(apaksa)
            if teksts:
                return teksts

        return None
    saturs = dabut_tekstu(payload)

    return saturs or "(saturs nav iegūts)"

#def sagatavo_tekstu():

"""
f-cija main()
 kā rezultātu atgriež vārdnīcas tipa mainīgo info, kas satur vēstules tēmu, saturu un avota marķējumu 'ep'
"""
def main(pub=None):
    pieslegsanas()

    try:
        service = build("gmail", "v1", credentials = creds)

        vestules = vestulu_saraksts(service)

        if not vestules:
            print("Tukšs")
            pub.publish("Tukšs")
        else:
            saturs = izvelne(service, vestules, pub)
            print(saturs)
            return saturs
    except HttpError as error:
        #TODO apstrādāt Gmail API kļūdas
        print(f"Notika kļūda: {error}")
        pub.publish(f"Notika kļūda: {error}")

if __name__ == "__main__":
    main()
