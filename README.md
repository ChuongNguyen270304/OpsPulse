# OpsPulse
### The Pulse of Business Operations

**Turning raw procurement data into actionable business insights.**

OpsPulse is a data analytics project that transforms raw and inconsistent procurement data into structured information to support better business decisions.

Using Python, MySQL, and Power BI, the project automates data processing and provides insights into purchasing activities, supplier spending, and procurement costs.

## Business Objectives

Procurement teams often spend considerable time collecting, cleaning, and analyzing data from different sources. OpsPulse aims to make this process more efficient and provide a clearer picture of purchasing activities.

The project helps businesses:

- **Improve supplier selection:** Compare suppliers based on historical spending and purchasing volumes.
- **Identify cost optimization opportunities:** Highlight major spending areas and purchasing patterns.
- **Save time:** Automate repetitive data cleaning and processing tasks with Python.
- **Support decision-making:** Turn raw data into accessible insights through interactive dashboards.

## Tech Stack

| Technology | Application |
|---|---|
| Python | ETL and data processing |
| Pandas | Data cleaning and transformation |
| MySQL | Data storage and management |
| SQL | Database design and queries |
| Power BI | Data visualization and reporting |
| DAX | KPI calculations |
| Pytest | Automated testing |

## Data Pipeline

```text
Raw CSV Files
     ↓
MySQL Staging Layer
     ↓
Python ETL Pipeline
     ↓
Data Cleaning & Transformation
     ↓
Data Validation & Loading
     ↓
MySQL Curated Layer
     ↓
Power BI Dashboard
```

## Key Features

- Processed approximately **2.37 million purchase records** using chunk-based extraction.
- Cleaned and transformed inconsistent data using Python and Pandas.
- Designed a MySQL dimensional model with supplier, product, and store dimensions.
- Implemented surrogate key mapping and foreign key relationships.
- Added ETL logging, error handling, and data validation.
- Implemented Upsert to support safe data reruns.
- Used Pytest to test data validation logic.

## Power BI – Procurement Overview

The dashboard provides an overview of procurement activities through:

**Key Metrics**
- Total Spend
- Total Quantity
- Purchase Lines
- Active Suppliers
- Average Unit Cost

**Visual Analysis**
- Monthly Purchase Spend
- Top 10 Suppliers by Spend
- Purchase Spend by Brand

Interactive filters allow users to explore data by purchase date, supplier, brand, and store.

![OpsPulse Procurement Overview](docs/images/procurement_overview_page-0001.jpg)

## Project Structure

```text
OpsPulse/
├── Python/       # Python ETL and tests
├── SQL/          # Database and table scripts
├── docs/         # Project documentation
├── README.md
└── .gitignore
```

## Limitations & Future Improvements

The current version focuses on procurement analytics. The available data does not include expected delivery dates or supplier quality information, so delivery performance and supplier quality scores cannot yet be reliably evaluated.

Future improvements may include:
- Inventory monitoring and valuation.
- More advanced supplier analysis.
- Additional procurement cost optimization metrics.

---
## AI Assistance & Acknowledgements

ChatGPT (OpenAI) was used as an AI development assistant throughout this project to support architectural discussions, project planning, technical explanations, implementation suggestions, code reviews, and debugging.

The project author carried out the hands-on implementation, adapted suggested solutions, executed and tested the ETL pipeline, designed the database structures, and developed the Power BI dashboard.

AI-generated suggestions and code examples were reviewed and adapted as part of the development process.

**OpsPulse – The Pulse of Business Operations.**
