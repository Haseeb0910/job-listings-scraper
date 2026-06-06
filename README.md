# 🕷️ Job Listings Scraper — Python Automation

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

A Python web scraper that automatically extracts **remote job listings** from RemoteOK and exports them into clean **Excel (.xlsx)** and **CSV** files — saving hours of manual job searching.

---

## 📸 Output Preview

| Job Title | Company | Location | Salary | Skills | Date Posted |
|-----------|---------|----------|--------|--------|-------------|
| Python Developer | TechCorp | Remote | $80k-$100k | Python, Django | 2026-06-01 |
| Data Engineer | DataFlow Inc | Remote | $90k-$120k | Python, SQL | 2026-06-02 |
| ML Engineer | AI Solutions | Remote | $100k-$140k | Python, TensorFlow | 2026-06-03 |

---

## ⚙️ Features

- ✅ Scrapes real-time job listings automatically
- ✅ Extracts: Job Title, Company, Location, Salary, Skills, Date Posted, Job URL
- ✅ Exports to **Excel** and **CSV** with one click
- ✅ Customizable search tag (python, data, automation, etc.)
- ✅ Clean, readable code with error handling

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/job-listings-scraper.git
cd job-listings-scraper
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the scraper
```bash
python job_scraper.py
```

### 4. Check output files
- 📗 `job_listings.xlsx` — Open in Excel
- 📄 `job_listings.csv` — Open in any text editor

---

## 🔧 Customization

Open `job_scraper.py` and change these settings at the top:

```python
SEARCH_TAG = "python"   # Change to: data, excel, automation, javascript, etc.
MAX_JOBS   = 50         # How many jobs to scrape
```

---

## 📦 Requirements

- Python 3.8+
- requests
- beautifulsoup4
- pandas
- openpyxl

---

## 👨‍💻 Author

**Haseeb** — Python Developer & Automation Specialist
- 🔗 Fiverr: [haseebautomates](https://www.fiverr.com/haseebautomates)
- 💼 Skills: Python, Web Scraping, Data Analytics, Excel, SQL

---

## 📄 License

This project is licensed under the MIT License.