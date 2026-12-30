import pandas as pd


COLUMNS = ["name", "country", "web_pages", "domains"]


def make_text(value):
    if value is None:
        return ""

    if isinstance(value, list):
        return "; ".join(str(item).strip() for item in value if item)

    return str(value).strip()


def transform_data(records):
    df = pd.DataFrame(records)

    for column in COLUMNS:
        if column not in df.columns:
            df[column] = ""

    df = df[COLUMNS].copy()

    for column in COLUMNS:
        df[column] = df[column].apply(make_text)

    df["name"] = df["name"].str.strip()
    df["country"] = df["country"].str.strip()

    df = df[df["name"] != ""].copy()

    df["country"] = df["country"].replace({
        "United kingdom": "United Kingdom",
        "united kingdom": "United Kingdom"
    })

    duplicate_count = int(df.duplicated(subset=["name", "country"]).sum())
    df = df.drop_duplicates(subset=["name", "country"]).reset_index(drop=True)

    return df, duplicate_count
