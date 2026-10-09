import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

"""
Gmail API basics
"""
def main():
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first time.

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
        #ja nav derīgu pieslēgšānāš datu, tad ļāuj lietotājam pieslēģties
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                    "credentials.json", SCOPES
                    )
            creds = flow.run_local_server(port=0)

        #saglabā pieslēģšānāš datus nāķamajai lietošānai
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    try:
        #sauc Gmail API
        service = build("gmail", "v1", credentials=creds)
        results = service.users().messages().list(userId="me", maxResults = 5, includeSpamTrash=False).execute()
        vestules = results.get("messages", [])

        if not vestules:
            print("Nav vēstuļu")
            return
        print("Vēstules:")
        for vestule in vestules:
            msg = service.users().messages().get(
                    userId="me", id=vestule["id"], format="metadata",
                    metadataHeaders=["Subject", "From"]).execute()

            headers = msg["payload"]["headers"]
            tema = []
            sutitajs = []
            for h in headers:
                if h["name"] == "Subject":
                    tema.append(h["value"])
                elif h["name"] == "From":
                    sutitajs.append(h["value"])
            print(f"{tema} - {sutitajs}")

    except HttpError as error:
        #TODO apstrādāt Gmail API kļūdas
        print(f"Notika kļūda: {error}")

if __name__ == "__main__":
    main()


