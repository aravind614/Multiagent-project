import os

from google.oauth2.credentials import Credentials

from googleapiclient.discovery import build

from googleapiclient.http import MediaFileUpload

from langchain_core.tools import tool

from langchain_google_community.gmail.utils import (
    build_resource_service,
    get_gmail_credentials
)


current_dir = os.path.dirname(os.path.abspath(__file__))

credentials = get_gmail_credentials(

    token_file=os.path.join(current_dir, "token_drive.json"),

    scopes=[
        "https://www.googleapis.com/auth/drive"
    ],

    client_sercret_file=os.path.join(current_dir, "credentials.json")

)

service = build(
    "drive",
    "v3",
    credentials=credentials
)


@tool
def upload_file(file_path:str)->str:
    """
    Upload a file to Google Drive.
    """

    metadata = {

        "name": os.path.basename(file_path)

    }

    media = MediaFileUpload(file_path)

    file = service.files().create(

        body=metadata,

        media_body=media,

        fields="id"

    ).execute()

    return f"Uploaded Successfully.\nFile ID : {file['id']}"


@tool
def list_drive_files()->str:
    """
    List files from Google Drive.
    """

    results = service.files().list(

        pageSize=10,

        fields="files(id,name)"

    ).execute()

    files = results.get("files", [])

    if len(files)==0:
        return "No Files"

    output=""

    for file in files:

        output += f"{file['name']} ({file['id']})\n"

    return output



drive_tools = [

    upload_file,

    list_drive_files

]