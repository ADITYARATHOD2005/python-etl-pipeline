import pandas as pd
from datetime import datetime
import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

INPUT_FILE = os.path.join(DATA_DIR, "sales_raw.csv")
OUTPUT_FILE = os.path.join(DATA_DIR, "sales_cleaned.csv")


def extract():
    print("Extracting data...")
    df = pd.read_csv(INPUT_FILE)
    return df


def transform(df):
    print("Transforming data...")

    # Remove rows with missing amount and create a full copy
    df = df.dropna(subset=["amount"]).copy()

    # Convert date column
    df.loc[:, "order_date"] = pd.to_datetime(df["order_date"])

    # Add processed timestamp
    df.loc[:, "processed_at"] = datetime.now()

    # Convert amount to float
    df.loc[:, "amount"] = df["amount"].astype(float)

    return df



def load(df):
    print("Loading data...")
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"Cleaned data saved to: {OUTPUT_FILE}")


def main():
    df = extract()
    df_transformed = transform(df)
    load(df_transformed)


if __name__ == "__main__":
    main()
