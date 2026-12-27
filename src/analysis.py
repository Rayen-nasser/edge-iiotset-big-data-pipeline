"""
Phase 4: Spark SQL Analytical Queries
Edge-IIoTset Dataset Analysis
"""

import os
from pyspark.sql import SparkSession

def main():
    print("=" * 60)
    print("SPARK SQL ANALYTICAL QUERIES")
    print("=" * 60)

    spark = SparkSession.builder \
        .appName("EdgeIIoTset-Spark-SQL") \
        .master("local[*]") \
        .config("spark.driver.memory", "4g") \
        .getOrCreate()

    spark.sparkContext.setLogLevel("WARN")

    # Read from the Parquet format we saved in Phase 3
    parquet_path = "output/cleaned_parquet/edge_iiotset_cleaned.parquet"
    print(f"\n[1] Reading cleaned data from Parquet: {parquet_path}")
    df = spark.read.parquet(parquet_path)

    # Register temporary SQL view
    df.createOrReplaceTempView("edge_iiotset_view")
    print("Temporary SQL view 'edge_iiotset_view' created successfully.")

    print("\n[2] Query 1: Total Record Count")
    q1 = spark.sql("SELECT COUNT(*) AS total_records FROM edge_iiotset_view")
    q1.show()

    print("\n[3] Query 2: Traffic Class Distribution (Normal vs Attack)")
    q2 = spark.sql("""
        SELECT Attack_label, COUNT(*) AS count,
               ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM edge_iiotset_view), 2) AS percentage
        FROM edge_iiotset_view
        GROUP BY Attack_label
        ORDER BY count DESC
    """)
    q2.show()

    print("\n[4] Query 3: Top 10 Attack Types")
    q3 = spark.sql("""
        SELECT Attack_type, COUNT(*) AS count
        FROM edge_iiotset_view
        GROUP BY Attack_type
        ORDER BY count DESC
        LIMIT 10
    """)
    q3.show()

    # Save analytical result to CSV
    os.makedirs("output/statistics", exist_ok=True)
    q3_pd = q3.toPandas()
    report_csv = "output/statistics/top_attacks_sql.csv"
    q3_pd.to_csv(report_csv, index=False)
    print(f"Top attacks SQL summary saved to {report_csv}")

    spark.stop()
    print("\nSpark SQL analysis completed successfully!")

if __name__ == "__main__":
    main()
