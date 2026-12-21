
from main import get_status, check_file_transfer

def test_application_status():
    result = get_status()
    assert result["application"] == "MFT Self Portal"
    assert result["status"] == "Running"

def test_file_transfer():
    result = check_file_transfer(
        "employee_data.csv",
        "SUCCESS"
    )
    assert result["filename"] == "employee_data.csv"
    assert result["transfer_status"] == "SUCCESS"
