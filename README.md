# 🕸️ Simple Web Scraper for University Courses

**Status:** Active / Educational Use  

This project is a **general-purpose web scraping tool** designed to extract structured information from websites by adjusting the HTML matching.  
It was used in this case to scrape courses from the [University of Rome “La Sapienza”](https://corsidilaurea.uniroma1.it/) website.

---

## ✨ Features

- Scrapes course information including:
  - Course name
  - Faculty
  - Type of course
  - Language
  - Website link
  - Learning objectives
  - Course description
  - Formative path (Percorso formativo)
  - Path description
  - Enrollment requirements

- Fully automated using Selenium and BeautifulSoup
- Stores scraped data in a **CSV file** (`sapienzacorsi.csv`)
- Can be adapted for other websites by adjusting HTML selectors

---

## 🛠️ Tech Stack

- Python 3.x
- **Selenium** (browser automation)
- **BeautifulSoup** (HTML parsing)
- **pandas** (data storage / CSV export)
- **webdriver-manager** (automatic ChromeDriver installation)

---

## ⚙️ Usage

1. Install dependencies:

```bash
pip install selenium bs4 pandas webdriver-manager
The output will be saved in sapienzacorsi.csv.

📊 Notes

The scraper navigates the website dynamically, following links for course objectives, course description, learning path, and enrollment requirements.

The structure of the HTML may change over time, so the scraper may require updates if the website layout changes.

Can be reused for other websites by adjusting the find / findAll HTML selectors in the code.



⚠️ Disclaimer

Do not scrape websites without proper consent and respect terms of service.
