import pyarrow as pa
import pyarrow.parquet as pq

def save_to_parquet(df, output_path):
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_path)
    print(f"[OK] Saved cleaned dataset to {output_path}")
