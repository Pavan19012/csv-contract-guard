
from fastapi.testclient import TestClient
from app.main import app
from app.config import MAX_FILE_SIZE

client = TestClient(app)


# TEST 1: Check homepage
def test_home_endpoint():

    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to CSV contract Guard!"


# TEST 2: Check backend health
def test_status_endpoint():

    response = client.get("/status")

    assert response.status_code == 200
    assert response.json()["status"] == "Healthy"


# TEST 3: Upload a valid CSV
def test_upload_valid_csv():

    csv_content = (
        "name,age,email\n"
        "Rahul,20,rahul@gmail.com\n"
        "Priya,21,priya@gmail.com\n"
    )

    response = client.post(
        "/upload",
        files={"file": ("students.csv", csv_content, "text/csv")}
    )

    assert response.status_code == 200

    result = response.json()

    assert result["success"] is True
    assert result["message"] == "CSV analyzed successfully"
    assert result["data"]["filename"] == "students.csv"
    assert "analysis" in result["data"]

    # Backward compatibility
    assert result["filename"] == "students.csv"
    assert "analysis" in result


# TEST 4: Reject an empty CSV
def test_upload_empty_csv():

    response = client.post(
        "/upload",
        files={"file": ("empty.csv", "", "text/csv")}
    )

    assert response.status_code == 400

    result = response.json()

    assert result["success"] is False
    assert result["message"] == "Uploaded CSV file is empty"
    assert result["data"] is None
    assert result["detail"] == result["message"]


# TEST 5: Reject malformed CSV
def test_upload_malformed_csv():

    csv_content = (
        "name,age,email\n"
        "Rahul,20,rahul@gmail.com\n"
        "Priya,21\n"
        "Aman,19,aman@gmail.com,extra\n"
    )

    response = client.post(
        "/upload",
        files={"file": ("malformed.csv", csv_content, "text/csv")}
    )

    assert response.status_code == 400

    result = response.json()

    assert result["success"] is False
    assert result["message"] == (
        "CSV file is malformed or incorrectly formatted."
    )
    assert result["data"] is None


# TEST 6: Reject CSV without expected headers
def test_upload_csv_without_headers():

    csv_content = (
        "Rahul,20,rahul@gmail.com\n"
        "Priya,21,priya@gmail.com\n"
    )

    response = client.post(
        "/upload",
        files={"file": ("no_headers.csv", csv_content, "text/csv")}
    )

    assert response.status_code == 400

    result = response.json()

    assert result["success"] is False
    assert result["data"] is None
    assert result["message"] == (
        "CSV file appears to be missing column headers."
    )


# TEST 7: Reject headers-only CSV
def test_upload_headers_only_csv():

    csv_content = "name,age,email\n"

    response = client.post(
        "/upload",
        files={"file": ("headers_only.csv", csv_content, "text/csv")}
    )

    assert response.status_code == 400

    result = response.json()

    assert result["success"] is False
    assert result["data"] is None
    assert result["message"] == (
        "CSV file contains headers but no records"
    )


# TEST 8: Reject request without uploaded file
def test_upload_without_file():

    response = client.post("/upload")

    assert response.status_code == 422

    result = response.json()

    assert result["success"] is False
    assert result["message"] == "Request validation failed"
    assert result["data"] is None


# TEST 9: Check success response structure
def test_success_response_structure():

    csv_content = (
        "name,age,email\n"
        "Rahul,20,rahul@gmail.com\n"
    )

    response = client.post(
        "/upload",
        files={"file": ("students.csv", csv_content, "text/csv")}
    )

    result = response.json()

    assert set(["success", "message", "data"]).issubset(result.keys())


# TEST 10: Check error response structure
def test_error_response_structure():

    response = client.post(
        "/upload",
        files={"file": ("empty.csv", "", "text/csv")}
    )

    result = response.json()

    assert "success" in result
    assert "message" in result
    assert "data" in result

    assert result["success"] is False
    assert result["data"] is None


# TEST 11: Check unexpected server errors
def test_unexpected_server_error(monkeypatch):

    def simulate_server_error(df):
        raise RuntimeError("Simulated internal failure")

    monkeypatch.setattr(
        "app.main.analyze_csv",
        simulate_server_error
    )

    error_client = TestClient(
        app,
        raise_server_exceptions=False
    )

    csv_content = (
        "name,age,email\n"
        "Rahul,20,rahul@gmail.com\n"
    )

    response = error_client.post(
        "/upload",
        files={"file": ("students.csv", csv_content, "text/csv")}
    )

    assert response.status_code == 500

    result = response.json()

    assert result["success"] is False
    assert result["message"] == (
        "An unexpected server error occurred"
    )
    assert result["data"] is None

    assert "Simulated internal failure" not in response.text


# TEST 12: Reject non-CSV file
def test_upload_non_csv_file():

    response = client.post(
        "/upload",
        files={
            "file": ("document.pdf", "some content", "application/pdf")
        }
    )

    assert response.status_code == 400
    assert response.json()["message"] == "Only CSV files are allowed."


# TEST 13: Reject oversized CSV
def test_upload_large_file():

    large_content = b"a" * (MAX_FILE_SIZE + 1)

    response = client.post(
        "/upload",
        files={
            "file": ("large.csv", large_content, "text/csv")
        }
    )

    assert response.status_code == 413
    assert response.json()["message"] == (
        f"File size exceeds the maximum limit of {MAX_FILE_SIZE / (1024 * 1024):g} MB."
    )


# TEST 14: Accept UTF-8 BOM encoded CSV
def test_upload_utf8_bom_csv():

    csv_content = (
        "name,age,email\n"
        "José,21,jose@gmail.com\n"
    ).encode("utf-8-sig")

    response = client.post(
        "/upload",
        files={
            "file": ("students_bom.csv", csv_content, "text/csv")
        }
    )

    assert response.status_code == 200

    result = response.json()

    assert result["success"] is True
    assert result["message"] == "CSV analyzed successfully"
    assert result["data"]["analysis"]["schema_validation"]["is_valid"] is True


# TEST 15: Reject invalid UTF-8 encoding
def test_upload_invalid_encoding():

    csv_content = (
        b"name,age,email\n"
        b"Rahul,\xff,rahul@gmail.com\n"
    )

    response = client.post(
        "/upload",
        files={
            "file": ("invalid_encoding.csv", csv_content, "text/csv")
        }
    )

    assert response.status_code == 400

    result = response.json()

    assert result["success"] is False
    assert result["message"] == (
        "CSV file encoding is invalid. Please upload a UTF-8 encoded CSV file."
    )
    assert result["data"] is None



# TEST: Accept CSV headers with surrounding whitespace
def test_upload_csv_with_whitespace_headers():

    csv_content = (
        " name , age , email \n"
        "Rahul,20,rahul@gmail.com\n"
        "Priya,21,priya@gmail.com\n"
    )

    response = client.post(
        "/upload",
        files={"file": ("students.csv", csv_content, "text/csv")}
    )

    assert response.status_code == 200
    assert response.json()["success"] is True
