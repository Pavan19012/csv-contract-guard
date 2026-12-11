# CSV Contract Guard

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![React](https://img.shields.io/badge/React-Frontend-61DAFB?logo=react)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Tests](https://img.shields.io/badge/Tests-32%20Passing-success)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

**CSV Contract Guard** is a full-stack CSV data quality and schema validation tool built with React, FastAPI and Pandas.

It helps identify common CSV data problems, validate uploaded files against a predefined schema, and generate a structured data quality report.

---

## Features

- **CSV Upload:** Upload CSV files through a React interface.
- **Schema Validation:** Detect missing and unexpected columns.
- **Required Field Validation:** Identify missing or empty required values.
- **Data Type Validation:** Detect values that do not match expected data types.
- **Email Validation:** Identify incorrectly formatted email addresses.
- **Missing Value Detection:** Detect null, empty and whitespace-only values.
- **Duplicate Detection:** Identify duplicate records.
- **Blank Row Detection:** Identify completely empty rows.
- **File Validation:** Handle empty, malformed, incorrectly encoded and oversized files.
- **Structured API Responses:** Return consistent success and error responses.
- **Automated Testing:** Backend functionality covered by pytest tests.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API |
| Pandas | CSV processing and data analysis |
| React | Frontend |
| Vite | Frontend development environment |
| CSS | Frontend styling |
| Pytest | Automated backend testing |
| Git & GitHub | Version control |

## Architecture

```mermaid
flowchart TD
    A[User] --> B[React Frontend]
    B --> C[FastAPI Backend]
    C --> D[CSV File Processing]
    D --> E[Pandas Analysis]
    E --> F[Schema Validation]
    E --> G[Data Quality Checks]
    F --> H[Structured Report]
    G --> H
    H --> C
    C --> B
    B --> I[Display Results]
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
│   └── config.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── ...
│
├── test/
│   ├── test_api.py
│   ├── test_analyzer.py
│   └── test_schema.py
│
├── .gitignore
├── .env
└── README.md
```

## Getting Started

Follow these instructions to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/Pavan19012/csv-contract-guard.git
cd csv-contract-guard
```

### 2. Set up the Python backend

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the backend dependencies:

```bash
python -m pip install "fastapi[standard]" pandas python-multipart pytest httpx python-dotenv
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
MAX_FILE_SIZE=10485760
```

This sets the maximum upload size to 10 MB.

### 4. Start the backend

From the project root, run:

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Set up the React frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at:

```text
http://localhost:5173
```

Keep both the backend and frontend running while using the application.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/status` | Backend health check |
| POST | `/upload` | Upload and analyze a CSV file |

### Upload API

**Endpoint:** `POST /upload`

**Request:** Multipart form data containing a CSV file with the field name `file`.

The API processes the uploaded file and returns a structured report containing file information, data quality results and schema validation results.

## Running Tests

Run the complete backend test suite from the project root:

```bash
python -m pytest -v
```

The project currently has **32 passing automated tests** covering schema validation, CSV analysis and API behavior.

## Screenshots

Screenshots of the application will be added here.

<!-- Add application screenshots here as the project develops. -->

## Future Improvements

- [ ] GitHub Actions for automated testing
- [ ] Deployment of the frontend and backend
- [ ] Support for user-defined schemas
- [ ] Downloadable validation reports
- [ ] Additional data quality checks
- [ ] Improved documentation and usage examples

## Contributing

Contributions, suggestions and bug reports are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Make your changes.
4. Add or update tests.
5. Submit a pull request.

## Author

**Pavan Prabhu**

GitHub: [@Pavan19012](https://github.com/Pavan19012)

---

If you find this project useful, consider giving it a star!