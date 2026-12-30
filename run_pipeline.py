from src.extract import extract_data
from src.transform import transform_data
from src.validate import validate_data
from src.load import save_data


def main():
    print("=" * 50)
    print("INTERNATIONAL UNIVERSITY EXPLORER - ETL PIPELINE")
    print("=" * 50)

    raw_records = extract_data()

    if not raw_records:
        print("No data was collected. Check your internet connection or API.")
        return

    transformed_df, duplicate_count = transform_data(raw_records)
    cleaned_df, invalid_count, errors = validate_data(transformed_df)

    save_data(raw_records, cleaned_df)

    print("\nPIPELINE SUMMARY")
    print(f"Raw records collected: {len(raw_records)}")
    print(f"Duplicates removed: {duplicate_count}")
    print(f"Invalid records rejected: {invalid_count}")
    print(f"Clean records saved: {len(cleaned_df)}")

    if errors:
        print("\nValidation issues:")
        for error in errors[:10]:
            print(error)

    print("\nPipeline completed.")


if __name__ == "__main__":
    main()
