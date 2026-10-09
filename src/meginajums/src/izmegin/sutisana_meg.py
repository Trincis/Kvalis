import base64
import os.path
from email.message import EmailMessage

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]

def gmail_create_draft():
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first time.
    if os.path.exists("/root/kvalim/src/meginajums/src/token.json"):
        creds = Credentials.from_authorized_user_file("/root/kvalim/src/meginajums/src/token.json", SCOPES)
        #ja nav derīgu pieslēgšanās datu, tad ļauj lietotājam pieslēgties
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("/root/kvalim/src/meginajums/src/credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        #saglabā pieslēgšanās datus nākamajai lietošanai
        with open("/root/kvalim/src/meginajums/src/token.json", "w") as token:
            token.write(creds.to_json())
    try:
        service = build("gmail", "v1", credentials=creds)

        message = EmailMessage()

        message.set_content("mēģinu")

        message["To"] = "katrinagraudina1@gmail.com"
        message["From"] = "katrinagraudina1@gmail.com"
        message["Subject"] = "Automatizēta vēstule"

        #iekodēta vēstule
        encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()

        create_message = {"raw": encoded_message}
        #pylint: disable=E1101 ?kas tas tāds?
        """
        draft = (
                service.users()
                .drafts()
                .create(userId="me", body=create_message)
                .execute()
                )
        print('Melnraksta id: ', draft["id"], '\nMelnraksta saturs: ', draft["message"])
        """
        send_message = (service.users().messages().send(
            userId="me", body=create_message).execute())
        print(f'Message id: {send_message["id"]}')

    except HttpError as error:
        print(f"Notika kļūda: {error}")
        message = None

    return message 

if __name__ == "__main__":
    gmail_create_draft()
