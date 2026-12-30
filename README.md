# Earthquake ETL Pipeline

## About Project

A Python ETL pipeline that extracts earthquake data from the [USGS Earthquake API](https://earthquake.usgs.gov/fdsnws/event/1/), transforms it into flat records and loads it into PostgreSQL.

## Features

- **Extract**: downloads events (magnitude 4+) in weekly windows to stay under the API's result limit.
- **Transform**: flattens the nested GeoJSON into one row per earthquake, with timestamps converted to UTC.
- **Load**: idempotent upserts (`ON CONFLICT DO UPDATE`), so the pipeline can be re-run without creating duplicates.
- **Incremental loads**: queries the latest date already stored and only requests what is missing.
- **Resilience**: automatic retries with exponential backoff, and failed windows are logged and reported without stopping the whole run.

## Tech Stack

![Python](https://img.shields.io/badge/python-%233670A0.svg?style=for-the-badge&logo=python&logoColor=ffdd54)
![Postgres](https://img.shields.io/badge/postgres-%23316192.svg?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)

_(Python 3.11+, PostgreSQL 16, Docker Compose, `requests`, `psycopg`, `python-dotenv`)_

## Getting started

1. Clone the repository and create a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate    # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and fill in the database credentials.

3. Start PostgreSQL and create the table:

   ```bash
   docker compose up -d
   docker compose exec -T db psql -U de -d sismos < sql/schema.sql
   ```

4. Run the pipeline:

   ```bash
   python src/main.py
   ```

The first run loads data from the configured start date up to today. Later runs resume from the most recent stored date.

## Project structure

```
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── sql/
│   ├── schema.sql      # table definition
│   └── ej_analisis.sql    # example analytical queries
└── src/
    ├── extract.py      # API client, retries, date windows
    ├── transform.py    # flattening and cleaning
    ├── load.py         # PostgreSQL connection and upsert
    └── main.py         # pipeline entry point
```

## Example queries

Earthquakes per day with average magnitude:

```sql
SELECT fecha::date AS dia, COUNT(*) AS sismos, ROUND(AVG(magnitud), 2) AS mag_promedio
FROM sismos
GROUP BY dia
ORDER BY dia;
```

More queries (top days, strongest quake per day, completeness check) are in `sql/ej_analisis.sql`.
