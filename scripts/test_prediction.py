# import requests
# import json

# URL = "http://127.0.0.1:8000/api/v1/predict/dynamic"

# base_payload = {
#     "user_id": "test_user_001",
#     "db_host": "localhost",
#     "db_port": "5432",
#     "db_user": "postgres",
#     "db_password": "postgres",
#     "db_name": "swiftops",
#     "table_name": "historical_logs"
# }

# def run_prediction_test():
#     print("--- SwiftOps Prediction Engine Test --- ")
    
#     print("\n[Test 1] Simulating a NORMAL incoming log (Key: 2)...")
#     payload_normal = base_payload.copy()
#     payload_normal["incoming_log_key"] = 8
    
#     try:
#         res_normal = requests.post(URL, json=payload_normal)
#         if res_normal.status_code == 200:
#             print("Response:")
#             print(json.dumps(res_normal.json(), indent=4))
#         else:
#             print(f"Failed: {res_normal.status_code} - {res_normal.text}")
            
#     except Exception as e:
#         print(f"Connection Error: {e}")

#     print("\n[Test 2] Simulating an ANOMALOUS incoming log (Key: 99)...")
#     payload_anomaly = base_payload.copy()
#     payload_anomaly["incoming_log_key"] = 22
    
#     try:
#         res_anomaly = requests.post(URL, json=payload_anomaly)
#         if res_anomaly.status_code == 200:
#             print("Response:")
#             print(json.dumps(res_anomaly.json(), indent=4))
#         else:
#             print(f"Failed: {res_anomaly.status_code} - {res_anomaly.text}")
            
#     except Exception as e:
#         print(f"Connection Error: {e}")

# if __name__ == "__main__":
#     run_prediction_test()

# import requests
# import json

# URL = "http://127.0.0.1:8000/api/v1/predict/dynamic"

# base_payload = {
#     "user_id": "test_user_001",
#     "db_host": "localhost",
#     "db_port": "5432",
#     "db_user": "postgres",
#     "db_password": "postgres",
#     "db_name": "swiftops",
#     "table_name": "historical_logs"
# }

# def print_response(response):
#     """Helper function to cleanly print the API response."""
#     try:
#         data = response.json()
#         print(f"  Status: {data.get('status')}")
#         print(f"  Is Fault: {data.get('is_fault')}")
#         print(f"  Anomaly Score: {data.get('anomaly_score'):.4f}")
        
#         if data.get('is_fault'):
#             print(f"  Anomalous Sequence: {data.get('logs_causing_anomaly')}")
#             print("\n --- AI Incident Report ---")
#             report = data.get('incident_report', 'No report generated.')
#             print(f"  {report}\n")
#         else:
#             print("  System operating normally. No report generated.\n")
            
#     except json.JSONDecodeError:
#         print(f"  Failed to parse JSON. Raw response: {response.text}")

# def run_prediction_test():
#     print("--- SwiftOps Smart Monitoring Engine Test ---\n")
    
#     print("[Test 1] Simulating a NORMAL incoming log (Key: 2)...")
#     payload_normal = base_payload.copy()
#     payload_normal["incoming_log_key"] = 2
    
#     try:
#         res_normal = requests.post(URL, json=payload_normal)
#         if res_normal.status_code == 200:
#             print("Success! Response:")
#             print_response(res_normal)
#         else:
#             print(f"Failed: {res_normal.status_code} - {res_normal.text}\n")
#     except Exception as e:
#         print(f"Connection Error: {e}\n")

#     print("[Test 2] Simulating an ANOMALOUS incoming log (Key: 99)...")
#     payload_anomaly = base_payload.copy()
#     payload_anomaly["incoming_log_key"] = 37
    
#     try:
#         res_anomaly = requests.post(URL, json=payload_anomaly)
#         if res_anomaly.status_code == 200:
#             print("Alert Triggered! Response:")
#             print_response(res_anomaly)
#         else:
#             print(f"Failed: {res_anomaly.status_code} - {res_anomaly.text}\n")
#     except Exception as e:
#         print(f"Connection Error: {e}\n")

# if __name__ == "__main__":
#     run_prediction_test()

import requests
import json

URL = "http://127.0.0.1:8000/api/v1/predict/dynamic"

base_payload = {
    "user_id": "test_user_001",
    "db_host": "localhost",
    "db_port": "5432",
    "db_user": "postgres",
    "db_password": "postgres", 
    "db_name": "swiftops",
    "table_name": "historical_logs"
}

def print_response(response):
    try:
        data = response.json()
        print(f"  Status: {data.get('status')}")
        print(f"  Anomaly Score: {data.get('anomaly_score'):.4f}")
        
        if data.get('is_fault'):
            print("\n  --- AI Incident Report ---")
            print(f"  {data.get('incident_report', 'No report generated.')}\n")
        else:
            print("  System operating normally.\n")
    except json.JSONDecodeError:
        print(f"  Failed to parse JSON: {response.text}")

def run_sequence_tests():
    print("--- SwiftOps Full Sequence Simulation --- \n")
    
    print("[Test 1] Simulating a highly expected, normal sequence...")
    payload_normal = base_payload.copy()
    payload_normal["sequence_override"] = [0, 1, 2, 0, 1, 2, 2, 2, 0, 3]
    payload_normal["incoming_log_key"] = 3 
    
    res_normal = requests.post(URL, json=payload_normal)
    print_response(res_normal)

    print("[Test 2] Simulating a chaotic, abnormal sequence...")
    payload_abnormal = base_payload.copy()
    payload_abnormal["sequence_override"] = [2, 2, 1, 1, 7, 4, 4, 7, 5, 0]
    payload_abnormal["incoming_log_key"] = 4
    
    res_abnormal = requests.post(URL, json=payload_abnormal)
    print_response(res_abnormal)

if __name__ == "__main__":
    run_sequence_tests()