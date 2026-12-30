from pathlib import Path
import pandas as pd


DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def save_data(raw_records, cleaned_df):
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    raw_df = pd.DataFrame(raw_records)

    for column in ["name", "country", "web_pages", "domains"]:
        if column not in raw_df.columns:
            raw_df[column] = ""

    raw_df = raw_df[["name", "country", "web_pages", "domains"]].copy()

    for column in ["web_pages", "domains"]:
        raw_df[column] = raw_df[column].apply(
            lambda value: "; ".join(value) if isinstance(value, list)
            else "" if value is None else str(value)
        )

    raw_path = DATA_DIR / "universities_raw.csv"
    cleaned_path = DATA_DIR / "universities_cleaned.csv"

    raw_df.to_csv(raw_path, index=False, encoding="utf-8-sig")
    cleaned_df.to_csv(cleaned_path, index=False, encoding="utf-8-sig")

    print(f"Raw dataset saved: {raw_path}")
    print(f"Cleaned dataset saved: {cleaned_path}")

    return raw_path, cleaned_path
