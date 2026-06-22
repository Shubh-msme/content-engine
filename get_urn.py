import requests
from config import LINKEDIN_ACCESS_TOKEN

url = "https://api.linkedin.com/v2/userinfo"

headers = {
    "Authorization": f"Bearer {LINKEDIN_ACCESS_TOKEN}"
}

response = requests.get(url, headers=headers)
data = response.json()

print("Full Response:", data)
print("\nYour LinkedIn ID:", data.get("sub"))
