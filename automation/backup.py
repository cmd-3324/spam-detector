from google_auth_httplib2 import Request
import yaml as yml
from pathlib import Path
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload
import logging

#______________________________ LOGGING ERROR ______________________

LOG_FILE_PATH = Path(__file__).parent / "backup.log"
logger = logging.getLogger(__name__)
handler = logging.FileHandler(LOG_FILE_PATH, "w+")
handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(name)s - %(message)s"))
logger.addHandler(handler)
logger.setLevel(logging.DEBUG)
#__________________________________________________________________

#_____________________________ GOOGLE DRIVE CONFIGURATIO ______________________
root = Path(__file__).parent.parent
CONFIG_PATH = root / "config.yaml"
TOKEN_URI = "https://oauth2.googleapis.com/token"
with open(CONFIG_PATH, "r") as f:
    cfg = yml.safe_load(f)
folders = cfg.get("folders", {})
gdrive = cfg.get("googleDriveBackup", {})

# _________________________________________________________________________________
creds = Credentials(
    token=None,
    refresh_token=  gdrive.get("GDRIVE_REFRESH_TOKEN"),
    client_id = gdrive.get("GDRIVE_CLIENT_ID"),
    client_secret = gdrive.get("GDRIVE_CLIENT_SECRET"),
    token_uri=TOKEN_URI,
)

service = build("drive", "v3", credentials=creds)


def make_folder(name, parent_id=None):
    meta = {"name": name, "mimeType": "application/vnd.google-apps.folder"}
    if parent_id:
        meta["parents"] = [parent_id]
        logger.info("Made Folder")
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
        try:
            media = MediaFileUpload(str(item), resumable=True)
            body = {"name": item.name, "parents": [folder_id]}
            service.files().create(body=body, media_body=media, fields="id").execute()
            logger.info("uploaded")
            print("uploaded", item)
        except HttpError as error:
            status_code = error.resp.status
            error_details = error.content.decode("utf-8")
            #reason = error_details.get("error", {}).get("errors", [{}])[0].get("reason")
            logger.exception(f"Reason : {error_details} ")
            print(f"HTTP {status_code}: {error_details} - {error._get_reason()}")
            
def upload_many(folders):
    try:
        for folder in folders:
            upload_folder(folder)
            logger.info("Uploaded folders.")
    except Exception as e:
        logger.exception(f"Problem : {e}")


if __name__ == "__main__":
    upload_many([root / name for name in folders])
