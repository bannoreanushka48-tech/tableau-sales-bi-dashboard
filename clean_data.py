"""
clean_data.py
-------------
Cleans the raw Superstore-India sales extract and writes a Tableau-ready CSV.

Usage (from the repository root):
    python scripts/clean_data.py

Input : data/raw/superstore_india_raw.csv
Output: data/cleaned/superstore_india_clean.csv
        data/cleaned/cleaning_log.txt   (what was changed and how many rows)
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "superstore_india_raw.csv"
OUT = ROOT / "data" / "cleaned" / "superstore_india_clean.csv"
LOG = ROOT / "data" / "cleaned" / "cleaning_log.txt"

# Orders dated after this are treated as invalid (data extracted on this date)
EXTRACT_DATE = pd.Timestamp("2026-11-26")

log = []


def note(msg):
    log.append(msg)
    print(msg)


def parse_mixed_dates(series):
    """Parse a column that mixes YYYY-MM-DD, DD/MM/YYYY and DD-Mon-YYYY."""
    s = series.astype(str).str.strip()
    out = pd.to_datetime(s, format="%Y-%m-%d", errors="coerce")
    for fmt in ("%d/%m/%Y", "%d-%b-%Y"):
        mask = out.isna()
        out[mask] = pd.to_datetime(s[mask], format=fmt, errors="coerce")
    return out


def main():
    df = pd.read_csv(RAW, dtype=str)
    note(f"Raw rows loaded: {len(df)}")

    # 1. Trim whitespace in every text column
    df = df.apply(lambda c: c.str.strip())

    # 2. Remove exact duplicate rows
    before = len(df)
    df = df.drop_duplicates()
    note(f"Removed {before - len(df)} duplicate rows")

    # 3. Standardise dates
    df["Order Date"] = parse_mixed_dates(df["Order Date"])
    df["Ship Date"] = parse_mixed_dates(df["Ship Date"])
    bad_dates = df["Order Date"].isna() | df["Ship Date"].isna()
    note(f"Dropped {int(bad_dates.sum())} rows with unparseable dates")
    df = df[~bad_dates]
    future = df["Order Date"] > EXTRACT_DATE
    note(f"Dropped {int(future.sum())} rows dated after {EXTRACT_DATE.date()}")
    df = df[~future]

    # 4. Standardise text casing
    df["Region"] = df["Region"].str.title()
    df["Customer Name"] = df["Customer Name"].str.title()

    # 5. Numeric columns (strip currency symbols / commas)
    for col in ["Unit Price", "Quantity", "Discount", "Sales", "Profit"]:
        df[col] = pd.to_numeric(
            df[col].str.replace("₹", "", regex=False).str.replace(",", "", regex=False),
            errors="coerce",
        )

    # 6. Discount stored as whole percent (e.g. 10 instead of 0.10)
    pct = df["Discount"] > 1
    df.loc[pct, "Discount"] = df.loc[pct, "Discount"] / 100
    note(f"Rescaled {int(pct.sum())} discounts entered as whole percentages")

    # 7. Fill missing categorical values using the customer / city lookup
    cust_seg = df.dropna(subset=["Segment"]).replace({"Segment": {"": pd.NA}}).dropna(
        subset=["Segment"]).groupby("Customer ID")["Segment"].agg(lambda s: s.mode().iat[0])
    seg_missing = df["Segment"].isna() | (df["Segment"] == "")
    df.loc[seg_missing, "Segment"] = df.loc[seg_missing, "Customer ID"].map(cust_seg)
    df["Segment"] = df["Segment"].fillna("Unknown")
    note(f"Filled {int(seg_missing.sum())} missing Segment values from customer history")

    city_missing = df["City"].isna() | (df["City"] == "")
    df.loc[city_missing, "City"] = "Unknown"
    note(f"Marked {int(city_missing.sum())} missing City values as 'Unknown'")

    # 8. Missing quantity -> recompute from Sales / (Unit Price * (1 - Discount))
    q_missing = df["Quantity"].isna()
    est = (df["Sales"] / (df["Unit Price"] * (1 - df["Discount"]))).round()
    df.loc[q_missing, "Quantity"] = est[q_missing]
    note(f"Recovered {int(q_missing.sum())} missing Quantity values from Sales/Price")

    # 9. Remove invalid business records
    invalid = (df["Quantity"] <= 0) | (df["Sales"] <= 0) | df["Quantity"].isna()
    note(f"Dropped {int(invalid.sum())} invalid rows (non-positive quantity/sales)")
    df = df[~invalid]

    # 10. Feature engineering for Tableau
    df["Quantity"] = df["Quantity"].astype(int)
    df["Year"] = df["Order Date"].dt.year
    df["Quarter"] = "Q" + df["Order Date"].dt.quarter.astype(str)
    df["Month"] = df["Order Date"].dt.month
    df["Month Name"] = df["Order Date"].dt.strftime("%b")
    df["Profit Margin"] = (df["Profit"] / df["Sales"]).round(4)
    df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days

    df = df.sort_values("Order Date").reset_index(drop=True)
    df["Order Date"] = df["Order Date"].dt.strftime("%Y-%m-%d")
    df["Ship Date"] = df["Ship Date"].dt.strftime("%Y-%m-%d")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False, encoding="utf-8")
    note(f"Clean rows written: {len(df)} -> {OUT.relative_to(ROOT)}")
    LOG.write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
