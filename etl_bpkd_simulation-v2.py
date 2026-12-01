"""
Skrip Simulasi ETL Data Engineer BPKD DKI Jakarta (v2)
-------------------------------------------------
Stack: Polars + SQLAlchemy + PostgreSQL 17
Fungsi:
1. Extract: Membaca data JSON Anggaran BPKD.
2. Transform: Menghitung sisa anggaran, persentase realisasi, dan penambahan scalar timestamp & metadata.
3. Load: Memuat data terstruktur ke database PostgreSQL 17.
"""

import os
from datetime import datetime
import polars as pl
from sqlalchemy import create_engine

def run_etl_pipeline():
    print("=== START ETL PIPELINE SIMULATION (v2): BPKD DKI JAKARTA ===")
    
    # 1. EXTRACT
    json_path = "sample_anggaran_bpkd.json"
    print(f"[*] [Extract] Membaca data sumber JSON dari {json_path}...")
    df_raw = pl.read_json(json_path)
    print(f"    [+] Total baris diekstrak: {len(df_raw)}")

    # 2. TRANSFORM
    print("[*] [Transform] Melakukan pemrosesan dan enrichment data menggunakan Polars...")
    df_transformed = df_raw.with_columns([
        (pl.col("pagu_anggaran") - pl.col("realisasi_anggaran")).alias("sisa_anggaran"),
        ((pl.col("realisasi_anggaran") / pl.col("pagu_anggaran")) * 100).round(2).alias("persen_realisasi"),
        pl.lit("BPKD_DE_PIPELINE").alias("created_by"),
        pl.lit(datetime.now()).alias("created_at")
    ])
    
    print("\n--- HASIL TRANSFORMASI DATA (POLARS DATAFRAME) ---")
    print(df_transformed)

    # 3. LOAD
    default_db_url = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:postgres123@postgres:5432/bpkd_de_db")
    
    # Normalisasi URL agar menggunakan psycopg2 jika URL diawali postgresql://
    if default_db_url.startswith("postgresql://"):
        db_url = default_db_url.replace("postgresql://", "postgresql+psycopg2://", 1)
    else:
        db_url = default_db_url

    print(f"\n[*] [Load] Menghubungkan ke PostgreSQL 17: {db_url}")
    engine = create_engine(db_url)

    table_name = "fact_realisasi_anggaran"
    df_transformed.to_pandas().to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False
    )
    print(f"[✓] [SUCCESS] Data berhasil dimuat ke tabel PostgreSQL !\n")

if __name__ == "__main__":
    run_etl_pipeline()
