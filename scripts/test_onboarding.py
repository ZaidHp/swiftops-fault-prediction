import requests
import json

# The endpoint we created in api/routes.py
URL = "http://127.0.0.1:8000/api/v1/train/onboard"

# Test data targeting your seeded PostgreSQL database
payload = {
    "user_id": "test_user_001",
    "db_host": "localhost",
    "db_port": "5432",
    "db_user": "postgres",
    "db_password": "postgres", # Replace with your actual password
    "db_name": "swiftops",
    "table_name": "historical_logs",
    "min_logs_required": 2000
}

def test_onboarding():
    print(f"🚀 Sending training request for user: {payload['user_id']}...")
    try:
        response = requests.post(URL, json=payload)
        
        if response.status_code == 200:
            print("✅ Success!")
            print(json.dumps(response.json(), indent=4))
        else:
            print(f"❌ Failed with status code: {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the FastAPI server. Is it running?")

if __name__ == "__main__":
    test_onboarding()