
import io
import logging
import pandas as pd

from fastapi import (
    FastAPI,
    File,
    UploadFile,
    HTTPException,
    Request,
    status
)

from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.schema import student_schema
from app.analyzer import analyze_csv
from app.responses import success_response, error_response
from app.config import MAX_FILE_SIZE


# LOGGING CONFIGURATION
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# APPLICATION CONFIGURATION
app = FastAPI(
    title="CSV Contract Guard",
    description="A tool for detecting CSV data quality issues",
    version="1.0.0"
)


# CORS CONFIGURATION
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://csv-contract-guard.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# GLOBAL HTTP EXCEPTION HANDLER
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):

    message = str(exc.detail)

    return JSONResponse(
        status_code=exc.status_code,
        content=error_response(message),
        headers=exc.headers
    )


# REQUEST VALIDATION ERROR HANDLER
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    logger.warning(
        "Request validation failed for path: %s",
        request.url.path
    )

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content=error_response("Request validation failed")
    )


# UNEXPECTED SERVER ERROR HANDLER
@app.exception_handler(Exception)
async def unexpected_exception_handler(
    request: Request,
    exc: Exception
):

    logger.exception(
        "Unexpected error occurred while processing request: %s",
        request.url.path
    )

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=error_response(
            "An unexpected server error occurred"
        )
    )


# HOME ENDPOINT
@app.get("/")
def home():
    return {
        "message": "Welcome to CSV contract Guard!"
    }


# HEALTH CHECK ENDPOINT
@app.get("/status")
def health_check():
    return {
        "status": "Healthy",
        "project": "CSV Contract Guard",
        "message": "Backend is running successfully"
    }


# CSV UPLOAD ENDPOINT
@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):

    # STEP 1: Validate file extension
    filename = file.filename or ""

    if not filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only CSV files are allowed."
        )

    # STEP 2: Read only up to the maximum allowed size + 1 byte
    try:
        contents = await file.read(MAX_FILE_SIZE + 1)
    finally:
        await file.close()

    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_CONTENT_TOO_LARGE,
            detail=f"File size exceeds the maximum limit of {MAX_FILE_SIZE / (1024 * 1024):g} MB."
        )

    # STEP 3: Reject empty files
    if len(contents) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded CSV file is empty"
        )

    # STEP 4: Parse CSV using Pandas
    try:
        df = pd.read_csv(
            io.BytesIO(contents),
            encoding="utf-8-sig"
        )

    except UnicodeDecodeError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="CSV file encoding is invalid. Please upload a UTF-8 encoded CSV file."
        )

    except pd.errors.EmptyDataError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded CSV file is empty"
        )

    except pd.errors.ParserError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="CSV file is malformed or incorrectly formatted."
        )

    # Normalize CSV column names
    df.columns = df.columns.astype(str).str.strip()

    # STEP 5: Validate CSV headers
    expected_columns = set(student_schema.keys())

    uploaded_columns = {
        str(column).strip()
        for column in df.columns
    }

    if not expected_columns.intersection(uploaded_columns):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="CSV file appears to be missing column headers."
        )

    # STEP 6: Reject files containing only headers
    if len(df) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="CSV file contains headers but no records"
        )

    # STEP 7: Analyze CSV
    result = analyze_csv(df)

    response_data = {
        "filename": filename,
        "analysis": result
    }

    response = success_response(
        message="CSV analyzed successfully",
        data=response_data
    )

    # Preserve compatibility with the existing React frontend
    response.update(response_data)

    return response





