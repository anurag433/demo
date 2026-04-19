import requests
import os
from dotenv import load_dotenv

load_dotenv()

GITHUB-TOKEN = os.getenv("GITHUB_TOKEN")
headers = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

OWNER = "anurag433"
REPO = "RentOrbits" 
PR_NUMBER = 1 

url = f"https://api.github.com/repos/{OWNER}/{REPO}/pulls/{PR_NUMBER}/files"

response = requests.get(url, headers=headers)

print("Status:", response.status_code)
print("Data:", response.json())
print("This is the demo git file to check the code reviewer signature and webhook ")