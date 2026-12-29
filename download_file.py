
import io
import os

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

# Paste the ID of the old file you selected
FILE_ID = input("Enter Google Drive File ID: ").strip()

os.makedirs("downloads", exist_ok=True)

creds = Credentials.from_authorized_user_file(
    "token.json", SCOPES
)

service = build("drive", "v3", credentials=creds)

# Get file information
file_info = service.files().get(
    fileId=FILE_ID,
    fields="id,name,mimeType"
).execute()

name = file_info["name"]
mime_type = file_info["mimeType"]

# Google Docs, Sheets, and Slides need to be exported.
export_types = {
    "application/vnd.google-apps.document": (
        "application/pdf", ".pdf"
    ),
    "application/vnd.google-apps.spreadsheet": (
        "text/csv", ".csv"
    ),
    "application/vnd.google-apps.presentation": (
        "application/pdf", ".pdf"
    ),
}

if mime_type.startswith("application/vnd.google-apps.") and (
    mime_type not in export_types
):
    raise ValueError(
        "This Google file type needs a supported export format."
    )

if mime_type in export_types:
    export_mime, extension = export_types[mime_type]
    request = service.files().export_media(
        fileId=FILE_ID, mimeType=export_mime
    )
    name = name + extension
else:
    request = service.files().get_media(fileId=FILE_ID)

# Save the downloaded file
safe_name = os.path.basename(name)
path = os.path.join("downloads", safe_name)

with open(path, "wb") as output:
    downloader = MediaIoBaseDownload(output, request)
    done = False

    while not done:
        status, done = downloader.next_chunk()
        if status:
            print(f"Download progress: {int(status.progress() * 100)}%")

print(f"\nDownload successful: {path}")
