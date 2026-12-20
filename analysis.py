"""Practice project: pandas data analysis starter (learning only)."""
import pandas as pd

def summarise(csv_path):
    df = pd.read_csv(csv_path)
    df = df.drop_duplicates().dropna()
    print(df.head())
    print(df.describe(include="all"))
    if "category" in df.columns and "amount" in df.columns:
        print(df.groupby("category")["amount"].sum().sort_values(ascending=False))
    return df

if __name__ == "__main__":
    # Sample in-memory data so the script runs without a CSV.
    data = {"category": ["food", "travel", "food"], "amount": [250, 1200, 400]}
    frame = pd.DataFrame(data)
    print(frame.groupby("category")["amount"].sum())
