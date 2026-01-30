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
#         print("API Response:")
#         print(json.dumps(data, indent=2))
#     else:
#         print(f"Error: {response.text}")
        
# except Exception as e:
#     print(f"Exception: {e}")

# print("\nTesting Django API endpoint...")
# try:
#     django_response = requests.get('http://localhost:5000/api/statistics/')
#     print(f"Django Status Code: {django_response.status_code}")
#     if django_response.status_code == 200:
#         django_data = django_response.json()
#         print("Django API Response:")
#         print(json.dumps(django_data, indent=2))
#     else:
#         print(f"Django Error: {django_response.text}")
        
# except Exception as e:
#     print(f"Django Exception: {e}")