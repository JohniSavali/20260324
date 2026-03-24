import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("CWA_API_KEY")
URL = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/O-A0002-001?Authorization={API_KEY}&limit=3&format=JSON"

resp = requests.get(URL, verify=False)
data = resp.json()

if data.get("success") == "true":
    stations = data["records"]["Station"]
    for s in stations:
        name = s["StationName"]
        rain = s["RainfallElement"]["Past1hr"]["Precipitation"]
        print(f"  {name}: {rain} mm/hr")
    print(f"\n[SUCCESS] CWA API works! Retrieved {len(stations)} stations.")
else:
    print("[ERROR] API call failed. Check your API key.")