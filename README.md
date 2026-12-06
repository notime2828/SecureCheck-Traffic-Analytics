# SecureCheck: A Python-SQL Digital Ledger for Police Post Logs

## 1. Project Overview

SecureCheck is a data analytics project designed to clean, analyse, store and visualise traffic stop records using Python, SQL and Streamlit.

The project transforms raw traffic stop data into structured information and provides an interactive dashboard for exploring traffic patterns, violations, arrests and search activities.

## 2. Project Objectives

- Clean and prepare raw traffic stop data.
- Identify missing values, duplicate records and suspicious age values.
- Store cleaned records in an SQLite database.
- Perform SQL-based data analysis.
- Build an interactive dashboard using Streamlit.
- Present useful descriptive insights through visualisations.

## 3. Technologies Used

- Python
- Pandas
- NumPy
- SQLite
- SQL
- Streamlit
- Plotly
- VS Code

## 4. Project Workflow

1. Data Collection – Import the original traffic stops CSV file.
2. Data Cleaning – Standardise columns, process dates and times, preserve missing values and create data-quality flags.
3. Database Creation – Load the cleaned dataset into SQLite.
4. SQL Analysis – Analyse traffic stops, violations, arrests, searches and age groups.
5. Dashboard Development – Create interactive visualisations using Streamlit and Plotly.

## 5. Project Files

- `Traffic_stops.csv` – Original dataset.
- `cleaned_traffic_stops.csv` – Cleaned dataset.
- `data_cleaning.py` – Data cleaning and preprocessing.
- `load_to_sql.py` – SQLite database creation and data loading.
- `sql_analysis.py` – SQL analytical queries.
- `securecheck.db` – SQLite database.
- `app.py` – Streamlit dashboard.
- `requirements.txt` – Python dependencies.

## 6. Key Analytical Areas

- Overall traffic stop volume.
- Traffic stops by violation category.
- Traffic stops by hour.
- Arrest rates by violation.
- Search status distribution.
- Drug-related stops by hour.
- Traffic stops by driver age group.

## 7. Dashboard Features

The interactive dashboard provides:

- KPI cards for total stops, arrests, searches and drug-related stops.
- Filters for country, violation and driver gender.
- Traffic stop trend visualisation.
- Violation and arrest-rate analysis.
- Search status distribution.
- Hourly and age-group analysis.
- Data-quality indicators.
- Detailed filtered records.

## 8. Important Data Quality Observations

The supplied dataset contains unusually uniform distributions across several categories.

Arrest rates across violation categories are approximately 49%–51%, and hourly traffic stop counts are also unusually similar.

Some records contain inconsistent search information, such as a recorded search type when `search_conducted` is false.

These observations should be treated as data-quality limitations. The results are descriptive and should not be interpreted as evidence of real-world policing behaviour or causal relationships.

## 9. How to Run the Project

Activate the virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

Run the scripts in this order:

```bash
python data_cleaning.py
python load_to_sql.py
python sql_analysis.py
```

Launch the dashboard:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

`http://localhost:8501`

## 10. Conclusion

SecureCheck demonstrates an end-to-end data analytics workflow using Python, SQL and Streamlit.

It converts raw traffic stop records into a structured database and interactive dashboard, while preserving data-quality issues for transparent analysis.

The project demonstrates practical skills in data cleaning, SQL querying, database management, exploratory data analysis and dashboard development.
