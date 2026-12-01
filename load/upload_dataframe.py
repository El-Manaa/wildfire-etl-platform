from polars import LazyFrame
from dotenv import dotenv_values
    
def use_storage_options() -> dict:
    dotenv_vals = dotenv_values('minio_c/.env.minio', verbose=True)
    return {
        "aws_endpoint_url": "http://{0}:{1}".format(dotenv_vals.get('HOST'), dotenv_vals.get('PORT')),
        "aws_access_key_id": dotenv_vals.get('ROOT_USER'),
        "aws_secret_access_key": dotenv_vals.get('ROOT_PASSWORD'),
        "aws_region": "us-east-1"
    }

def insert_parquet(
    lf: LazyFrame,
    parquet_name: str,
    dest_bucket: str,
    storage_options: dict = use_storage_options()
):
    lf.collect().write_parquet(
        file="s3://{0}/{1}".format(
            dest_bucket,
            parquet_name if parquet_name.endswith('.parquet') else (parquet_name + '.parquet')
        ),
        storage_options=storage_options
    )
