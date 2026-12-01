from extract.op_upload import download_archived_zip, upload_zip_folder
from duckdb import connect
from load.upload_dataframe import insert_parquet
from minio_c.configc import open_config
from minio_c.minio_client import create_client
from transform.dataframe_tr import get_lazyframe, prepare_all_tables

def main():
    folder_name = upload_zip_folder(
        minio_client = create_client(),
        config = open_config(),
        folder_name = download_archived_zip()
    )
    with connect() as conn:
        lf = get_lazyframe(conn)
        for table_name, table_lf in prepare_all_tables(lf):
            insert_parquet(
                lf = table_lf,
                parquet_name = table_name + folder_name.replace('ZIP', ''),
                dest_bucket= table_name.replace('_', '-')
            )

    
    
if __name__ == "__main__":
    main()
