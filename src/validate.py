import pandas as pd
from pydantic import BaseModel, ValidationError, field_validator


class University(BaseModel):
    name: str
    country: str
    web_pages: str = ""
    domains: str = ""

    @field_validator("name", "country")
    @classmethod
    def check_required_text(cls, value):
        if not value.strip():
            raise ValueError("This field cannot be empty.")
        return value.strip()


def validate_data(df):
    valid_records = []
    invalid_count = 0
    errors = []

    for index, row in df.iterrows():
        record = row.to_dict()

        try:
            university = University(**record)
            valid_records.append(university.model_dump())
        except ValidationError as error:
            invalid_count += 1
            errors.append(f"Row {index + 1}: {error}")

    valid_df = pd.DataFrame(valid_records, columns=[
        "name", "country", "web_pages", "domains"
    ])

    return valid_df, invalid_count, errors
