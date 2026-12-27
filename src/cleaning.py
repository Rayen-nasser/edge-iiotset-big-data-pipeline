"""
Phase 3: PySpark Data Cleaning and Processing
Edge-IIoTset Dataset Analysis
"""

import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count

def main():
    print("=" * 60)
    print("INITIALIZING SPARK SESSION")
    print("=" * 60)

    # Initialize SparkSession in local mode using all available CPU cores
    spark = SparkSession.builder \
        .appName("EdgeIIoTset-PySpark-Cleaning") \
        .master("local[*]") \
        .config("spark.driver.memory", os.getenv("SPARK_DRIVER_MEMORY", "3g")) \
        .getOrCreate()

    spark.sparkContext.setLogLevel("WARN")
    print(f"Spark Version: {spark.version}")

    # Prefer an explicitly mounted local dataset. HDFS is used only when configured.
    data_path = os.getenv("DATA_PATH", "dataset/train.csv")
    hdfs_path = os.getenv("HDFS_PATH")

    if hdfs_path:
        data_path = hdfs_path
        print(f"\n[1] Reading dataset from HDFS: {data_path}")
    else:
        print(f"\n[1] Reading dataset from local storage: {data_path}")

    df = spark.read \
        .option("header", "true") \
        .option("inferSchema", "true") \
        .csv(data_path)

    total_rows = df.count()
    total_cols = len(df.columns)
    print(f"\n[2] Dataset Loaded Successfully!")
    print(f" - Total Rows: {total_rows:,}")
    print(f" - Total Columns: {total_cols}")

    print("\n[3] Checking for Duplicates...")
    initial_count = df.count()
    df_cleaned = df.dropDuplicates()
    cleaned_count = df_cleaned.count()
    duplicates_removed = initial_count - cleaned_count
    print(f" - Duplicates removed: {duplicates_removed:,}")

    print("\n[4] Aggregating by Attack Type...")
    if "Attack_type" in df_cleaned.columns:
        attack_summary = df_cleaned.groupBy("Attack_type") \
            .agg(count("*").alias("record_count")) \
            .orderBy(col("record_count").desc())
        
        attack_summary.show(20, truncate=False)
    else:
        print("Column 'Attack_type' not found in schema.")

    print("\n[5] Saving Cleaned Results (CSV & Parquet)...")
    os.makedirs("output/cleaned_csv", exist_ok=True)
    os.makedirs("output/cleaned_parquet", exist_ok=True)

    # Save as Parquet (efficient columnar storage)
    parquet_path = "output/cleaned_parquet/edge_iiotset_cleaned.parquet"
    df_cleaned.write.mode("overwrite").parquet(parquet_path)
    print(f" - Saved Parquet to {parquet_path}")

    # Save as CSV
    csv_path = "output/cleaned_csv/edge_iiotset_cleaned.csv"
    df_cleaned.write.mode("overwrite").option("header", "true").csv(csv_path)
    print(f" - Saved CSV to {csv_path}")

    spark.stop()
    print("\nSpark processing pipeline completed successfully!")

if __name__ == "__main__":
    main()
