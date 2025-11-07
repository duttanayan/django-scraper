import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import certifi
import urllib3

# Disable SSL warnings temporarily
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def scrape_ibps_jobs():
    url = "https://www.ibps.in/career/"
    try:
        # Try secure request first
        response = requests.get(url, verify=certifi.where(), timeout=10)
        response.raise_for_status()
    except requests.exceptions.SSLError:
        print("⚠️ SSL verification failed, retrying without certificate verification...")
        # Fallback without SSL verify
        response = requests.get(url, verify=False, timeout=10)
        response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    jobs = []

    for a in soup.find_all("a", href=True):
        text = a.get_text(strip=True)
        href = a["href"]

        if any(word in text.lower() for word in ["recruitment", "notification", "advertisement", "result"]):
            if href.startswith("/"):
                href = "https://www.ibps.in" + href
            jobs.append({
                "Job Title": text,
                "Location": "Multiple Locations",
                "Post/Publish Date": datetime.now().strftime("%Y-%m-%d"),
                "Link": href
            })

    df = pd.DataFrame(jobs)
    df.to_csv("ibps_jobs.csv", index=False)
    print(f"✅ Saved {len(df)} job records to ibps_jobs.csv")

if __name__ == "__main__":
    scrape_ibps_jobs()
