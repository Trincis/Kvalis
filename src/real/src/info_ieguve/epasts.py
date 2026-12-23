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
import logging
from getkey import getkey, keys

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from google.auth.exceptions import GoogleAuthError, RefreshError

#from email.message import EmailMessage
import pazinojumi.zinojumi as zino
#from std_msgs.msg import String

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]#var tikai lasīt

PAZINO_KLUDA = "Neizdevās iegūt e-pastu"

log = logging.getLogger("burtot.epasts")

"""
f-cija pieslegsanas
nodrošina piesllēgšanos gmail sistēmai
ja iepriekš jau ir veikta autorizācija un ir sistēmas piešķirtais žetons(token.json), tad papildus autorizācija nav jāveic.
ja šī ir pirmreizēja autorizācija, tad tiek atvērts logs vai izvadīta saite, kura ved uz Gmail pieslēgšanās lapu, kur jāievada savi Gmail pieslēgšanās dati
"""
def pieslegsanas():
    print("piesledzamies")
    global creds
    creds = None

    try:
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
    except FileNotFoundError as e:
        print("Autorizācijas fails")
        raise zino.LapaKluda(f"Nav atrasts autorizācijas fails: {e.filename}") from e
    except RefreshError as e:
        print("Autorizējies vēlreiz")
        raise zino.LapaKluda("Gmail tokens nav derīgs vai beidzies tā termiņš. Izdzēs token.json un atkārtoti autorizējies") from e
    except GoogleAuthError as e:
        print("Gmail autorizācijas kļūda")
        raise zino.LapaKluda(f"Gmail autorizācijas kļūda: {type(e).__name__}") from e
    except ValueError as e:
        print("autorizējies vēleriz")
        raise zino.LapaKluda(f"Fails token.json ir bojāts; Izdzēs token.json un atkārtoti autorizējies") from e
    except OSError as e:
        print("Nesanāca pabeigt :(")
        raise zino.LapaKluda(f"Neizdevās pabeigt autorizāciju: {e}") from e

"""
f-cija vestulu_saraksts()
 kā rezultātu atgriež saraksta tipa mainīgo, kas sastāv no vārdnīcas tipa mainīgajiem, kas satur vēstules id, tēmu un sūtītāju
"""
def vestulu_saraksts(service, mekle='', birka='INBOX'):
    print("Dabūjam vēstuļu sarakstu")
    res = service.users().messages().list(userId="me", q=mekle, labelIds=birka).execute()
    vestules = res.get("messages", [])

    dati = []

    for v in vestules:
        msg = service.users().messages().get(
                userId="me", id=v["id"], format="metadata",
                metadataHeaders=["Subject", "From"]
                ).execute()
        try:
            headers = msg["payload"]["headers"]
        except KeyError as e:
            raise zino.SatursKluda(f"Vēstulei {v['id']} nav galveņu") from e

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
    if not vestules:
        raise zino.SatursKluda("Tukša izvēlne")
    index = 0

    while True:

        print(f"{vestules[index]['sūtītājs']} - {vestules[index]['tēma']}")
        if pub is not None:
            pub.publish(f"{vestules[index]['sūtītājs']} - {vestules[index]['tēma']}")

        key = getkey()
        if key == keys.LEFT:
            index = (index-1)%len(vestules)
        elif key == keys.RIGHT:
            index = (index+1)%len(vestules)
        elif key == keys.ENTER:
            saturs = dabut_saturu(service, vestules[index]["id"])
            #att64 = iegust_pielikumus(service, vestules[index]["id"])
            print("Veici savu izvēli")
            saturs = {"nosaukums": vestules[index]['tēma'], "saturs": saturs, "avots": "ep"}
            return saturs
        else:
            log.info("Lietotājs atcēla izvēli")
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

    try:
        for dala in dalas(vestule["payload"]):
            kermenis = dala["body"]
            if "attachmentId" in kermenis:
                attels = service.users().messagess().attachements().get(
                        userid=user_id, messageid=vid, id=kermenis["attachment"]
                        ).execute()
                dati = attels["data"]
            else:
                dati = kermenis.get("data") #mazs fails far būt epasta ķermenī
                if not dati:
                    continue

            baiti = base64.urlsafe_b64decode(dati)
            attels64 = base64.b64encode(baiti).decode("ascii")
            att64.append(attels64)
    except (KeyError, ValueError) as e:
        raise zino.SatursKluda(f"Nevarēja nolasīt vēstules {vid} pielikumus ({e!r})") from e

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
        print("dabūjam tekstu pa gabaliem")
        if dala.get("mimeType") in ("text/plain", "text/html")  and "data" in dala.get("body", {}):
            dati = dala["body"]["data"]
            return base64.urlsafe_b64decode(dati + "=" * (-len(dala)%4)).decode("utf-8", errors="replace")
        for apaksa in dala.get("parts", []):
            teksts = dabut_tekstu(apaksa)
            if teksts:
                print("Dabūts!")
                return teksts

        return None
    try:
        saturs = dabut_tekstu(payload)
        print("Dabūjām tekstu pilnu")
    except (KeyError, ValueError) as e:
        print("Nedabūjām tekstu")
        raise zino.SatursKluda(f"Neizdevās iegūt vēstules {vid} saturu ({e!r})") from e

    return saturs #or "(saturs nav iegūts)"

#def sagatavo_tekstu():

"""
f-cija main()
 kā rezultātu atgriež vārdnīcas tipa mainīgo info, kas satur vēstules tēmu, saturu un avota marķējumu 'ep'
"""
def main(pub=None):
    try:
        pieslegsanas()
        service = build("gmail", "v1", credentials = creds)
        vestules = vestulu_saraksts(service)

        if not vestules:
            print("Tukšs")
            if pub is not None:
                pub.publish("Tukšs")
        else:
            saturs = izvelne(service, vestules, pub)
            print("Saturs dabūts")
            if not saturs:
                print("nedabūja saturu")
                return None
            print(saturs)
            return saturs

    except HttpError as error:
        print(f"Gmail API kļūda (HTTP {error.resp.status}): {error}")
        if pub is not None:
            pub.publish(PAZINO_KLUDA)
    except (zino.LapaKluda, zino.SatursKluda, GoogleAuthError, OSError) as e:
        print(f"epasta iegūšana neizdevās: {e}")
        if pub is not None:
            pub.publish(PAZINO_KLUDA)
    return None

if __name__ == "__main__":
    main()
