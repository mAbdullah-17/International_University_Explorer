
import requests

API_URL = "API_URL"  

COUNTRIES = ["Pakistan", "China", "United Kingdom", "Germany"]


def extract_data():
    all_universities = []

    for country in COUNTRIES:
        print(f"\nCollecting universities from {country}...")

        try:
            response = requests.get(
                API_URL,
                params={"country": country},
                timeout=20
            )

            response.raise_for_status()

            data = response.json()

            if not isinstance(data, list):
                print("Invalid API response.")
                continue

            all_universities.extend(data)

            print(f"Collected: {len(data)} universities")

        except requests.exceptions.RequestException as error:
            print(f"Request failed: {error}")

        except ValueError as error:
            print(f"JSON error: {error}")

    print("\nTotal universities collected:", len(all_universities))

    return all_universities


if __name__ == "__main__":
    universities = extract_data()

    if universities:
        print("\nFirst university:")
        print(universities[0])
    else:
        print("\nNo university records collected.")
