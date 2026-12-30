import requests
import os
from dotenv import load_dotenv
from datetime import date
from pathlib import Path

load_dotenv()

CIK = "0000320193"
URL = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{CIK}.json"
HEADERS = {"User-Agent": os.getenv("SEC_USER_AGENT")}

response = requests.get(URL, headers=HEADERS)
response.raise_for_status()
print(response.status_code, len(response.content))

out = Path("data/raw") / f"sec_aapl_{date.today()}.json"
out.write_bytes(response.content)
print("saved", out)