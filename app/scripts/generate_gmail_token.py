import os
from dotenv import load_dotenv

from google_auth_oauthlib.flow import InstalledAppFlow


load_dotenv()

print("CLIENT ID:", os.getenv("GMAIL_CLIENT_ID"))
print("CLIENT SECRET:", os.getenv("GMAIL_CLIENT_SECRET"))

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly"
]


def generate_refresh_token():

    client_config = {
        "installed": {
            "client_id": os.getenv("GMAIL_CLIENT_ID"),
            "client_secret": os.getenv("GMAIL_CLIENT_SECRET"),
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
        }
    }

    flow = InstalledAppFlow.from_client_config(
        client_config,
        SCOPES
    )

    credentials = flow.run_local_server(
        port=8080
    )

    print("\nAuthorization successful!")

    print("\nRefresh Token:")
    print(credentials.refresh_token)

    print("\nAdd this to your .env file:")
    print(
        f"GMAIL_REFRESH_TOKEN={credentials.refresh_token}"
    )


if __name__ == "__main__":
    generate_refresh_token()