import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import time
import random

print("=" * 55)
print("   Job Listings Scraper — by HaseebaAutomates")
print("   Scraping: Python Jobs from RemoteOK")
print("=" * 55)

# ─────────────────────────────────────────────
# CONFIG — Change these to customize your search
# ─────────────────────────────────────────────
SEARCH_TAG   = "python"        # Change to: data, excel, automation, etc.
MAX_JOBS     = 50              # How many jobs to scrape
OUTPUT_EXCEL = "job_listings.xlsx"
OUTPUT_CSV   = "job_listings.csv"
# ─────────────────────────────────────────────

URL = f"https://remoteok.com/api?tag={SEARCH_TAG}"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/124.0.0.0 Safari/537.36",
    "Accept": "application/json",
    "Referer": "https://remoteok.com/",
}

print(f"\n🔍 Searching for '{SEARCH_TAG}' jobs...")
print("⏳ Please wait...\n")
time.sleep(2)

try:
    response = requests.get(URL, headers=HEADERS, timeout=20)
    response.raise_for_status()

    raw = response.json()
    # First item is metadata, skip it
    job_list = [item for item in raw if isinstance(item, dict) and item.get("position")]

    jobs = []
    for job in job_list[:MAX_JOBS]:
        title    = job.get("position", "N/A")
        company  = job.get("company", "N/A")
        location = job.get("location") or "Remote"
        salary   = job.get("salary") or "Not specified"
        tags     = ", ".join(job.get("tags", [])[:5]) or "N/A"
        url_link = job.get("url", "N/A")
        epoch    = job.get("epoch", None)
        if epoch:
            date_posted = datetime.fromtimestamp(epoch).strftime("%Y-%m-%d")
        else:
            date_posted = "N/A"

        jobs.append({
            "Job Title"   : title,
            "Company"     : company,
            "Location"    : location,
            "Salary"      : salary,
            "Skills/Tags" : tags,
            "Date Posted" : date_posted,
            "Job URL"     : url_link,
        })

    if not jobs:
        raise ValueError("No jobs returned from API.")

    # ── Save to Excel & CSV ──────────────────
    df = pd.DataFrame(jobs)
    df.to_excel(OUTPUT_EXCEL, index=False)
    df.to_csv(OUTPUT_CSV, index=False)

    # ── Print preview ────────────────────────
    print(f"✅  Scraped {len(jobs)} job listings successfully!\n")
    print(f"{'─'*55}")
    print(f"{'#':<4} {'Job Title':<30} {'Company':<20}")
    print(f"{'─'*55}")
    for i, j in enumerate(jobs[:10], 1):
        print(f"{i:<4} {j['Job Title'][:29]:<30} {j['Company'][:19]:<20}")
    if len(jobs) > 10:
        print(f"  ... and {len(jobs)-10} more jobs saved to file.")
    print(f"{'─'*55}")

    print(f"\n💾  Files saved:")
    print(f"    📗  {OUTPUT_EXCEL}")
    print(f"    📄  {OUTPUT_CSV}")
    print("\n🎉  Done! Open the Excel file to see all job data.\n")

except requests.exceptions.ConnectionError:
    print("❌  No internet connection. Please check your network.")
except requests.exceptions.HTTPError as e:
    print(f"❌  HTTP Error: {e}")
    print("    Tip: Try changing SEARCH_TAG or running again later.")
except ValueError as e:
    print(f"⚠️   {e}")
except Exception as e:
    print(f"❌  Unexpected error: {e}")