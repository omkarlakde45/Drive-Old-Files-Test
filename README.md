# Google Drive Old Files Test

## Project Overview

This project explores how to access Google Drive using the official Google Drive API and the rclone command-line tool. It demonstrates how to list older files, download files, and read text from PDF documents.

## Objectives

- Connect to Google Drive using OAuth 2.0 authentication.
- List files that were modified before 1 January 2025.
- Save file information to a CSV file.
- Download selected files from Google Drive.
- Extract text from downloaded PDF files.
- Compare file listings obtained through the Google Drive API and rclone.

## Technologies Used

- Python
- Google Drive API
- OAuth 2.0
- rclone
- Google API Python Client
- pypdf

## Project Files

| File | Purpose |
|---|---|
| `drive_test.py` | Lists older Google Drive files and exports results to CSV. |
| `download_file.py` | Downloads a selected file from Google Drive. |
| `read_file.py` | Extracts text from a PDF file. |
| `compare_drive.py` | Identifies older files from the rclone file listing. |
| `old_files_before_2025.csv` | Results from the Google Drive API search. |
| `drive_files.json` | File metadata exported by rclone. |
| `rclone_old_files.txt` | List of files modified before 2025 according to rclone. |
| `requirements.txt` | Python dependencies required for the project. |

## Setup Instructions

### 1. Install Python Dependencies

Open PowerShell in the project folder and run:

```powershell
python -m pip install -r requirements.txt
```

### 2. Configure Google Drive API

1. Create a project in Google Cloud Console.
2. Enable the Google Drive API.
3. Configure OAuth consent and create a Desktop application OAuth client.
4. Save the downloaded OAuth client file as `credentials.json` in the project folder.
5. Run the Python script and complete the Google sign-in and authorization process.

Use read-only access wherever possible. The scripts require valid authentication and permission to access the selected files.

### 3. List Older Files

Run:

```powershell
python drive_test.py
```

The script searches for files modified before 1 January 2025 and saves the results to `old_files_before_2025.csv`.

### 4. Download and Read a File

Run the download script:

```powershell
python download_file.py
```

Then run the PDF-reading script:

```powershell
python read_file.py
```

These scripts must be configured with the correct file ID and local file path.

### 5. List Files Using rclone

After installing and configuring rclone with Google Drive access, run:

```powershell
.\rclone-v1.75.2-windows-amd64\rclone.exe lsf mydrive: --max-depth 1
```

Export file metadata:

```powershell
.\rclone-v1.75.2-windows-amd64\rclone.exe lsjson mydrive: --recursive --files-only | Out-File -Encoding utf8 drive_files.json
```

Compare the results:

```powershell
python compare_drive.py
```

The comparison script saves older file entries to `rclone_old_files.txt`.

## Results

The initial Google Drive API query returned 16 entries modified before 2025. The rclone listing contained 58 files in total, of which 9 were identified as modified before 2025.

These counts differ because the two listings may use different scopes, metadata, file types, or query behavior. The results should therefore be treated as an initial comparison rather than proof that every older file has been found.

## Security and Privacy

- Do not share `credentials.json`, `token.json`, or `rclone.conf`.
- Do not upload OAuth tokens or client secrets to GitHub.
- Avoid including private downloaded files or sensitive file metadata in the submission.
- Only access files you are authorized to view.

## Conclusion

This project demonstrates two ways to access and list Google Drive files: the official Google Drive API and rclone. It also shows how to download selected files, inspect PDF text, and compare file listings. Access to older files depends on account permissions, available metadata, and the scope of the query.
