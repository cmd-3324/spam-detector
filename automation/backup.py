import yaml as yml 
from pathlib import Path
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

#_____________________________ GOOGLE DRIVE CONFIGURATIO ______________________
CONFIG_PATH = Path(__file__).parent.parent / "config.yaml"
TOKEN_URI = "https://oauth2.googleapis.com/token"
with open(CONFIG_PATH, "r") as f:
    cfg = yml.safe_load(f)
folders = cfg.get("folders", {})
gdrive = cfg.get("googleDriveBackup", {})
# _________________________________________________________________________________
creds = Credentials(
    token=None,  
    refresh_token=gdrive.get("GDRIVE_REFRESH_TOKEN", ""),
    client_id=gdrive.get("GDRIVE_CLIENT_ID"),
    client_secret=gdrive("GDRIVE_CLIENT_SECRET"),
    token_uri=TOKEN_URI,
)

service = build("drive", "v3", credentials=creds)


def make_folder(name, parent_id=None):
    meta = {"name": name, "mimeType": "application/vnd.google-apps.folder"}
    if parent_id:
        meta["parents"] = [parent_id]
    return service.files().create(body=meta, fields="id").execute()["id"]


def upload_folder(local, parent_id="root"):
    local = Path(local)
    q = (f"name='{local.name}' and '{parent_id}' in parents "
         "and mimeType='application/vnd.google-apps.folder' and trashed=false")
    found = service.files().list(q=q, fields="files(id)").execute()["files"]
    folder_id = found[0]["id"] if found else make_folder(local.name, parent_id)
    for item in sorted(local.iterdir()):
        if item.is_dir():
            upload_folder(item, folder_id)
            continue
        q = f"name='{item.name}' and '{folder_id}' in parents and trashed=false"
        if service.files().list(q=q, fields="files(id)").execute()["files"]:
            print("skip", item)
            continue
        media = MediaFileUpload(str(item), resumable=True)
        body = {"name": item.name, "parents": [folder_id]}
        service.files().create(body=body, media_body=media, fields="id").execute()
        print("uploaded", item)


if __name__ == "__main__":
    for folder in folders:
        upload_folder(folder)