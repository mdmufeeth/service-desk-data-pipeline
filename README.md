# Service Desk Ticket Data Pipeline

## Project Overview
This project demonstrates a basic data engineering pipeline using Python, Pandas, and MySQL. It processes service desk ticket data, performs data quality checks, cleans the dataset, and loads the processed records into a MySQL database for SQL analysis.

## Dataset
- **Dataset:** IT Incidents
- **Source:** [Mendeley Data](https://data.mendeley.com/datasets/7pfzrjpct7/1)
- **Records:** 48,549
- **Columns:** 9

## Technologies Used
- Python
- Pandas
- MySQL
- MySQL Workbench
- SQLAlchemy
- Git and GitHub

## Pipeline Workflow
1. Extract the original CSV dataset.
2. Explore the dataset using Pandas.
3. Perform data quality checks.
4. Clean missing and empty ticket titles.
5. Validate the cleaned dataset.
6. Load the cleaned data into MySQL.
7. Perform SQL analysis.

## Data Cleaning
- Removed unnecessary leading and trailing spaces from text fields.
- Replaced missing ticket titles with `Untitled ticket`.
- Replaced empty ticket titles with `Untitled ticket`.
- Preserved the original raw dataset.

## Data Quality Results
- Original records: 48,549
- Completely duplicate rows: 0
- Duplicate ticket descriptions: 0
- Missing titles after cleaning: 0
- Empty titles after cleaning: 0

## Database Details
- Database: `service_desk_db`
- Table: `service_tickets`
- Records loaded: 48,549

## SQL Analysis
The following analyses were performed:
- Total ticket count
- Ticket distribution by category
- Ticket distribution by urgency
- Ticket distribution by impact

## Project Outcome
Successfully built a basic end-to-end data pipeline that cleans, validates, and loads 48,549 service desk tickets into MySQL for further analysis.



## Pipeline Architecture

```mermaid
flowchart TD
    A["Raw CSV Dataset"] --> B["Data Exploration"]
    B --> C["Data Quality Checks"]
    C --> D["Data Cleaning"]
    D --> E["Data Validation"]
    E --> F["Load into MySQL"]
    F --> G["SQL Analysis"]
    G --> H["Insights and Results"]
```
