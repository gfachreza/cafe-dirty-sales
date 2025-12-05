from etl.extract import load_raw_csv
from etl.transform import clean_dataframe
from etl.load_parquet import save_to_parquet
from etl.upload_to_minio import upload_parquet_to_minio
from etl.create_bucket_if_not_exists import create_bucket_if_not_exists

RAW_PATH = "data/dirty_cafe_sales.csv"
CLEANED_PATH = "data/sales_cleaned.parquet"

BUCKET = "warehouse"
OBJECT_NAME = "sales/sales_cleaned.parquet"


def main():
    print("Loading raw CSV...")
    df_raw = load_raw_csv(RAW_PATH)

    print("Cleaning dataframe...")
    df_clean = clean_dataframe(df_raw)

    print("Saving to Parquet...")
    save_to_parquet(df_clean, CLEANED_PATH)

    print("Ensuring MinIO bucket exists...")
    create_bucket_if_not_exists(BUCKET)

    print("Uploading to MinIO...")
    upload_parquet_to_minio(CLEANED_PATH, BUCKET, OBJECT_NAME)

    print("Pipeline completed successfully.")

if __name__ == "__main__":
    main()
