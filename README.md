# International University Explorer

A Python-based Programming for AI project that collects university directory information from Pakistan, China, the United Kingdom, and Germany using the HipoLabs Universities API. It cleans and validates the records, saves CSV datasets, performs exploratory data analysis, and displays the results in a Streamlit dashboard.

## Project objectives

- Collect university records from a public API.
- Transform and clean the collected data with Pandas.
- Validate records with Pydantic.
- Save raw and cleaned datasets as CSV files.
- Analyze country distribution and data completeness.
- Explore and download university records through Streamlit.

## Data source

HipoLabs Universities API:

`https://universities.hipolabs.com/`

The application requests data using the country search endpoint. The selected countries are Pakistan, China, United Kingdom, and Germany.

The API provides directory information such as university name, country, website URLs, and domains. It does not provide scholarships, admission deadlines, tuition fees, rankings, or official recognition status. Records and links may be incomplete or outdated and are not independently verified by this project.

## Technology stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | API requests |
| Pandas | Data cleaning and analysis |
| Pydantic | Record validation |
| CSV | Data storage |
| Streamlit | Interactive dashboard |
| Plotly | Interactive charts |
| Git and GitHub | Version control and source hosting |
| Streamlit Community Cloud | Deployment |

## Folder structure

```text
international-university-explorer/
├── data/
│   ├── universities_raw.csv
│   └── universities_cleaned.csv
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   └── load.py
├── assets/
├── app.py
├── run_pipeline.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Python and Git should be installed.

Open PowerShell in the project folder and activate the existing virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies if needed:

```powershell
pip install -r requirements.txt
```

## Run the ETL pipeline

```powershell
python run_pipeline.py
```

The pipeline performs these steps:

1. Extract records from the API for the four selected countries.
2. Transform fields into a consistent tabular structure.
3. Remove records without university names.
4. Remove duplicate university records based on name and country.
5. Validate required fields using Pydantic.
6. Save raw and cleaned CSV files in `data/`.

## Run the dashboard

Run the ETL pipeline first. Then execute:

```powershell
streamlit run app.py
```

The dashboard includes:

- Overview metrics.
- University records by country.
- Country distribution chart.
- University name search.
- Country filter.
- University information table.
- Website and domain availability charts.
- Dataset download.

## Data fields

| Field | Description |
|---|---|
| name | University name |
| country | Country returned by the API |
| web_pages | Available website URLs, separated by semicolons |
| domains | Available website domains, separated by semicolons |

## Data limitations

- Some records may not include websites or domains.
- Website links are not checked for availability.
- API data may be outdated or incomplete.
- The application does not provide scholarship or admissions information.
- Counts and charts are calculated from the locally collected dataset.

## GitHub

Do not upload the `.venv` folder. The `.gitignore` file excludes it and common temporary files.

Example commands:

```powershell
git init
git add .
git commit -m "Initial project"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the URL of your own GitHub repository.

## Streamlit Community Cloud deployment

1. Push the project to GitHub.
2. Sign in to Streamlit Community Cloud.
3. Create a new app and select the repository.
4. Set the main file path to `app.py`.
5. Deploy the application.

The dashboard reads the cleaned CSV file. Run the ETL pipeline and include the generated `data/universities_cleaned.csv` in the repository before deployment if you want the deployed dashboard to have data immediately.

## License and attribution

University directory data is retrieved from the HipoLabs Universities API. Check the provider's terms and availability before distributing the project.
