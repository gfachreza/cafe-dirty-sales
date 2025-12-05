import pandas as pd
from collections import defaultdict

BAD_VALUES = ["UNKNOWN", "ERROR", "", None, "nan", "NaN"]

def build_price_map(df_valid):
    """
    Create price_map = item → mode(price per unit)
    Also create duplicate price list.
    """
    price_map = (
        df_valid[df_valid["Price Per Unit"] > 0]
        .groupby("Item")["Price Per Unit"]
        .agg(lambda x: x.mode().iloc[0])
        .to_dict()
    )

    price_item = defaultdict(list)
    for item, price in price_map.items():
        price_item[price].append(item)

    duplicate_prices = [p for p, items in price_item.items() if len(items) > 1]

    return price_map, duplicate_prices


# ---------------------------------------------------------------------------  
# FIX FUNCTIONS  
# ---------------------------------------------------------------------------  

def fix_price_from_item(row, price_map):
    price = pd.to_numeric(row["Price Per Unit"], errors="coerce")
    if pd.isna(price):
        return price_map.get(row["Item"], price)
    return price


def fix_price_from_quantity_and_total(row):
    q = pd.to_numeric(row["Quantity"], errors="coerce")
    p = pd.to_numeric(row["Price Per Unit"], errors="coerce")
    t = pd.to_numeric(row["Total Spent"], errors="coerce")

    if pd.isna(p) and pd.notna(q) and pd.notna(t):
        return t / q
    return p


def fix_quantity(row):
    q = pd.to_numeric(row["Quantity"], errors="coerce")
    p = pd.to_numeric(row["Price Per Unit"], errors="coerce")
    t = pd.to_numeric(row["Total Spent"], errors="coerce")

    if pd.isna(q) and pd.notna(p) and pd.notna(t):
        return t / p
    return q


def fix_total(row):
    q = pd.to_numeric(row["Quantity"], errors="coerce")
    p = pd.to_numeric(row["Price Per Unit"], errors="coerce")
    t = pd.to_numeric(row["Total Spent"], errors="coerce")

    if pd.isna(t) and pd.notna(q) and pd.notna(p):
        return q * p
    return t


def fix_item(row, price_map, duplicate_prices):
    item = row["Item"]

    # If item already valid → keep it
    if pd.notna(item) and item not in BAD_VALUES:
        return item

    # Try infer from price
    p = pd.to_numeric(row["Price Per Unit"], errors="coerce")

    # If price invalid → cannot infer
    if pd.isna(p):
        return item

    # If price belongs to multiple items → ambiguous
    if p in duplicate_prices:
        return item

    # Otherwise infer unique item
    for k, v in price_map.items():
        if v == p:
            return k

    return item


# ---------------------------------------------------------------------------  
# MAIN CLEAN FUNCTION  
# ---------------------------------------------------------------------------  

def clean_dataframe(df_raw):
    df = df_raw.copy()

    # Ensure date coercion early
    df["Transaction Date"] = pd.to_datetime(df["Transaction Date"], errors="coerce")

    # Identify valid rows for building price map
    df_valid = df.copy()
    df_valid = df_valid[
        df_valid["Item"].notna()
        & df_valid["Quantity"].notna()
        & df_valid["Price Per Unit"].notna()
        & df_valid["Total Spent"].notna()
        & ~df_valid["Item"].isin(BAD_VALUES)
        & ~df_valid["Quantity"].isin(BAD_VALUES)
        & ~df_valid["Price Per Unit"].isin(BAD_VALUES)
        & ~df_valid["Total Spent"].isin(BAD_VALUES)
    ]

    # Convert data types
    df_valid["Quantity"] = df_valid["Quantity"].astype(int)
    df_valid["Price Per Unit"] = df_valid["Price Per Unit"].astype(float)
    df_valid["Total Spent"] = df_valid["Total Spent"].astype(float)

    # Build price map
    price_map, duplicate_prices = build_price_map(df_valid)

    # Apply fixes
    df["Price Per Unit"] = df.apply(fix_price_from_item, axis=1, price_map=price_map)
    df["Price Per Unit"] = df.apply(fix_price_from_quantity_and_total, axis=1)

    df["Quantity"] = df.apply(fix_quantity, axis=1)
    df["Total Spent"] = df.apply(fix_total, axis=1)

    df["Item"] = df.apply(
        fix_item,
        axis=1,
        price_map=price_map,
        duplicate_prices=duplicate_prices,
    )

    return df
