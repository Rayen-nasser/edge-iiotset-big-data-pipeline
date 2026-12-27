"""
Phase 1: Dataset Exploration with Pandas
Edge-IIoTset Dataset Analysis
"""

import os
import pandas as pd

def explore_dataset(file_path: str):
    print("=" * 60)
    print(f"EXPLORING DATASET: {file_path}")
    print("=" * 60)

    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found!")
        return

    print("\nLoading full dataset...")
    df = pd.read_csv(file_path)
    
    print(f"\n[3] Dataset Dimensions:")
    print(f" - Rows: {df.shape[0]:,}")
    print(f" - Columns: {df.shape[1]:,}")

    print("\n[4] Missing Values Check:")
    missing = df.isnull().sum()
    missing_cols = missing[missing > 0]
    if len(missing_cols) > 0:
        print(f"Columns with missing values: {len(missing_cols)}")
    else:
        print("No missing values found in the dataset!")

    print("\n[5] Traffic Classification / Label Columns:")
    for col in ['Attack_type', 'Attack_label']:
        if col in df.columns:
            print(f"\nDistribution of '{col}':")
            counts = df[col].value_counts()
            print(counts)

    # Save summary report
    os.makedirs("output/statistics", exist_ok=True)
    report_path = "output/statistics/exploration_report.txt"
    with open(report_path, "w") as f:
        f.write("Edge-IIoTset Dataset Exploration Report\n")
        f.write("=" * 40 + "\n")
        f.write(f"File: {file_path}\n")
        f.write(f"Total Rows: {df.shape[0]:,}\n")
        f.write(f"Total Columns: {df.shape[1]:,}\n")
        if 'Attack_type' in df.columns:
            f.write("\nAttack Type Distribution:\n")
            f.write(df['Attack_type'].astype(str).value_counts().to_string() + "\n")
        if 'Attack_label' in df.columns:
            f.write("\nAttack Label Distribution:\n")
            f.write(df['Attack_label'].astype(str).value_counts().to_string() + "\n")
            
    print(f"\nExploration report saved to {report_path}")

if __name__ == "__main__":
    target_file = "dataset/train.csv"
    explore_dataset(target_file)
