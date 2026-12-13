# CSV Contract Guard

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-Frontend-61DAFB.svg)](https://react.dev/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458.svg)](https://pandas.pydata.org/)
[![Tests](https://github.com/Pavan19012/csv-contract-guard/actions/workflows/tests.yml/badge.svg)](https://github.com/Pavan19012/csv-contract-guard/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**CSV Contract Guard** is a web-based CSV data quality validation tool that helps users identify structural and data-related issues in CSV files before using them in applications, databases, or analytics pipelines.

It combines a React frontend with a FastAPI backend to analyze uploaded CSV files and generate an understandable data quality report.

## Live Application

- **Live Demo:** https://csv-contract-guard.vercel.app/
- **Backend API:** https://csv-contract-guard.onrender.com
- **GitHub Repository:** https://github.com/Pavan19012/csv-contract-guard

## Features

- **CSV Upload:** Upload CSV files through a simple web interface.
- **Schema Validation:** Detect missing and unexpected columns.
- **Data Type Validation:** Identify values that do not match expected data types.
- **Required Field Validation:** Detect missing and empty required fields.
- **Email Validation:** Identify invalid email addresses.
- **Missing Value Detection:** Find missing and blank values.
- **Duplicate Detection:** Identify duplicate records.
- **Structured Reports:** Display validation results in an understandable format.
- **Error Handling:** Handle invalid files, malformed CSVs, and upload errors.
- **Automated Testing:** Backend functionality is tested using pytest.
- **Continuous Integration:** GitHub Actions automatically runs the test suite.

## Screenshots

### Main Interface

![Main Interface](docs/screenshots/main-interface.png)

### Data Quality Report

![Data Quality Report](docs/screenshots/data-quality-report.png)

### Additional Data Quality Report

![Additional Data Quality Report](docs/screenshots/data-quality-report_1.2.png)

### Email Validation

![Email Validation](docs/screenshots/email-validation.png)

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite, CSS |
| Backend | Python, FastAPI |
| Data Processing | Pandas |
| Testing | Pytest |
| API Communication | Fetch API |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |
| Backend Deployment | Render |
| Frontend Deployment | Vercel |

## Architecture

```mermaid
flowchart TD
    A[User] --> B[React Frontend]
    B --> C[CSV Upload]
    C --> D[FastAPI Backend]
    D --> E[Pandas Data Processing]
    E --> F[Schema Validation]
    E --> G[Data Quality Analysis]
    F --> H[Validation Results]
    G --> H
    H --> I[JSON Response]
    I --> B
    B --> J[Data Quality Report]
```

## Project Structure

```text
csv-contract-guard/
│
├── app/
│   ├── main.py
│   ├── analyzer.py
│   ├── schema.py
│   ├── responses.py