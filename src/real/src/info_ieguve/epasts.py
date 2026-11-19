"""
Programma izveidota 26.10.2026

Programma izgūst Gmail epasta vēstules ar Gmail API
Sobrīt šo programmu izmantot var tikai ar 2 epastiem, kas ir norādīti Google Workspace kā testēšanas epasti ?

Pēdējās izmaiņas: 17.11.2026 - komentāri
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
            return {"nosaukums": vestules[index]['tēma'], "saturs": saturs, "att64": None, "avots": "ep"}
        else:
            print("izgāja")#kkā mož loggot šo, bet ne izvadīt uz ekrāna?
            return 0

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
        if dala.get("mimeType") == "text/plain" and "data" in dala.get("body", {}):
            return base64.urlsafe_b64decode(dala["body"]["data"]).decode("utf-8", errors="replace")
        for apaksa in dala.get("parts", []):
            teksts = dabut_tekstu(apaksa)
            if teksts:
                return teksts
            else: return None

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
            return saturs
    except HttpError as error:
        #TODO apstrādāt Gmail API kļūdas
        print(f"Notika kļūda: {error}")
        pub.publish(f"Notika kļūda: {error}")

if __name__ == "__main__":
    main()
