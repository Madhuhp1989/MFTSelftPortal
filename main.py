
from datetime import datetime

def get_status():
    return {
        "application": "MFT Self Portal",
        "status": "Running",
        "environment": "Development",
        "timestamp": datetime.now().isoformat()
    }

def check_file_transfer(filename, status):
    return {
        "filename": filename,
        "transfer_status": status
    }

if __name__ == "__main__":
    print("MFT Self Portal Application")
    print(get_status())
    print(check_file_transfer("employee_data.csv", "SUCCESS"))
