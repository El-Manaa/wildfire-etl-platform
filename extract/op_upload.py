from minio import Minio
from pathlib import Path
from configparser import ConfigParser
from subprocess import run

def download_archived_zip():
    p = run(
        ('./extract/download-zip.sh',),
        capture_output=True,
        text=True,
        shell=True
    )
    return p.stdout.strip()
        

def upload_zip_folder(
    config: ConfigParser,
    minio_client: Minio,
    folder_name: str = None
) -> str:
    for i in range(2):
        ZIPS_PATH = Path("./minio_c/downloaded-zip") / folder_name
        minio_client.fput_object(
            bucket_name = config.get("Buckets", "j{}-bucket".format(i+1)),
            object_name = folder_name.replace('ZIP', f'j{i+1}') + '.zip',
            file_path = ZIPS_PATH / 'J{}_VIIRS_C2_Global_24h.zip'.format(i+1)
        )
    return folder_name

