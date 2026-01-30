# import requests
# import json

# # Test Tender247 API directly
# TENDER247_API_URL = "https://partnersdataapi.tender247.com/T247Data/demo/api/tender-data"
# TENDER247_API_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo2OTUwMTUsImNvbXBhbnlfbmFtZSI6IkRlbW8gUHJvZmlsZSIsInZhbGlkX3VwdG8iOiIyMDI3LTEyLTMwVDE4OjMwOjAwLjAwMFoiLCJjb21wYW55X3NlcnZpY2VfaWQiOjEsInVzZXJfZW1haWxfc2VydmljZV9xdWVyeV9pZCI6NzI1MzksImlhdCI6MTc2OTYwMzU0MSwiZXhwIjoxODMwMTkxMzk5fQ.3DYMkI-o-CwF8A-QK-W1E8QZjW5Ynfgou_ZuuQtl3vI"

# headers = {
#     'Authorization': f'Bearer {TENDER247_API_TOKEN}',
#     'Content-Type': 'application/json'
# }

# print("Testing Tender247 API...")
# try:
#     response = requests.get(TENDER247_API_URL, headers=headers, timeout=30)
#     print(f"Status Code: {response.status_code}")
    
#     if response.status_code == 200:
#         data = response.json()
#         print("API Response Structure:")
#         if isinstance(data, dict):
#             print("Keys:", list(data.keys()))
#             for key, value in data.items():
#                 print(f"{key}: {type(value)} - {str(value)[:100]}...")
#         elif isinstance(data, list):
#             print("Response is a list with", len(data), "items")
#             if data:
#                 print("First item keys:", list(data[0].keys()) if isinstance(data[0], dict) else "Not a dict")
#         else:
#             print("Response type:", type(data))
#             print("Response:", str(data)[:200])
#     else:
#         print(f"Error: {response.text}")
        
# except Exception as e:
#     print(f"Exception: {e}")
#     print("The API might be unreachable or returning an error")