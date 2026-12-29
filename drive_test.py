
import csv
import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
CUTOFF = "2025-01-01T00:00:00"


def main():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json", SCOPES
        )

    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            "credentials.json", SCOPES
        )
        creds = flow.run_local_server(port=0)

    with open("token.json", "w") as token:
        token.write(creds.to_json())

    service = build("drive", "v3", credentials=creds)
    all_files = []
    page_token = None

    while True:
        result = service.files().list(
            q=f"modifiedTime < '{CUTOFF}' and trashed = false",
            pageSize=1000,
            orderBy="modifiedTime asc",
            pageToken=page_token,
            fields=(
                "nextPageToken, files(id,name,mimeType,"
                "createdTime,modifiedTime,size,webViewLink)"
            ),
            includeItemsFromAllDrives=True,
            supportsAllDrives=True,
        ).execute()

        files = result.get("files", [])
        all_files.extend(files)
        print(f"Files found so far: {len(all_files)}")

        page_token = result.get("nextPageToken")
        if not page_token:
            break

    with open("old_files_before_2025.csv", "w",
              newline="", encoding="utf-8-sig") as output:
        columns = [
            "name", "mimeType", "createdTime",
            "modifiedTime", "size", "id", "webViewLink"
        ]
        writer = csv.DictWriter(output, fieldnames=columns)
        writer.writeheader()
        writer.writerows(all_files)

    print(f"\nTotal matching files: {len(all_files)}")
    print("Results saved to old_files_before_2025.csv")


if __name__ == "__main__":
    main()
