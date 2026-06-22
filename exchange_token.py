import requests
from config import LINKEDIN_CLIENT_ID, LINKEDIN_CLIENT_SECRET

CODE = "PASTE_THE_AUTHORIZATION_CODE_YOU_GOT_FROM_generate_token.py_HERE"
REDIRECT_URI = "http://localhost:8000"

response = requests.post(
    "https://www.linkedin.com/oauth/v2/accessToken",
    data={
        "grant_type": "authorization_code",
        "code": CODE,
        "redirect_uri": REDIRECT_URI,
        "client_id": LINKEDIN_CLIENT_ID,
        "client_secret": LINKEDIN_CLIENT_SECRET,
    }
)

data = response.json()
print("Full Response:", data)
print("\nAccess Token:", data.get("access_token"))
