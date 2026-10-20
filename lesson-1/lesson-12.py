import requests
from bs4 import BeautifulSoup
import sqlite3
import csv
import json
import os

# =========================
# 1-TASK: WEATHER SCRAPING
# =========================

def weather_task():
    print("\n--- 1-TASK: Weather Parsing ---")

    with open("weather.html", "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file, "html.parser")

    rows = soup.select("tbody tr")

    weather_data = []
    temperatures = []

    for row in rows:
        cols = row.find_all("td")
        day = cols[0].text
        temp = cols[1].text.replace("°C", "")
        condition = cols[2].text

        weather_data.append((day, int(temp), condition))
        temperatures.append(int(temp))

        print(f"{day} | {temp}°C | {condition}")

    # Eng yuqori harorat
    max_temp = max(temperatures)
    hottest_days = [d for d, t, c in weather_data if t == max_temp]
    print("\nEng yuqori harorat:", max_temp, "°C")
    print("Kun(lar):", ", ".join(hottest_days))

    # Sunny kunlar
    sunny_days = [d for d, t, c in weather_data if c.lower() == "sunny"]
    print("Sunny kunlar:", ", ".join(sunny_days))

    # O'rtacha harorat
    avg_temp = sum(temperatures) / len(temperatures)
    print("O'rtacha harorat:", round(avg_temp, 2), "°C")


# =========================
# 2-TASK: JOB SCRAPING
# =========================

def create_jobs_db():
    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        company TEXT,
        location TEXT,
        description TEXT,
        link TEXT,
        UNIQUE(title, company, location)
    )
    """)

    conn.commit()
    conn.close()


def scrape_jobs():
    print("\n--- 2-TASK: Job Scraping ---")

    url = "https://realpython.github.io/fake-jobs/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    job_cards = soup.find_all("div", class_="card-content")

    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

    for job in job_cards:
        title = job.find("h2").text.strip()
        company = job.find("h3").text.strip()
        location = job.find("p", class_="location").text.strip()
        description = job.find_all("p")[1].text.strip()
        link = job.find("a")["href"]

        # Incremental load (duplicate oldini olish)
        cursor.execute("""
        SELECT description, link FROM jobs
        WHERE title=? AND company=? AND location=?
        """, (title, company, location))

        existing = cursor.fetchone()

        if existing is None:
            cursor.execute("""
            INSERT INTO jobs (title, company, location, description, link)
            VALUES (?, ?, ?, ?, ?)
            """, (title, company, location, description, link))
            print("Yangi ish qo'shildi:", title)

        else:
            # Update tracking
            if existing[0] != description or existing[1] != link:
                cursor.execute("""
                UPDATE jobs
                SET description=?, link=?
                WHERE title=? AND company=? AND location=?
                """, (description, link, title, company, location))
                print("Ish yangilandi:", title)

    conn.commit()
    conn.close()


def filter_and_export(location=None, company=None):
    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

    query = "SELECT title, company, location, description, link FROM jobs WHERE 1=1"
    params = []

    if location:
        query += " AND location=?"
        params.append(location)

    if company:
        query += " AND company=?"
        params.append(company)

    cursor.execute(query, params)
    results = cursor.fetchall()

    with open("filtered_jobs.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Company", "Location", "Description", "Link"])
        writer.writerows(results)

    print("CSV faylga export qilindi.")
    conn.close()


# =========================
# 3-TASK: DEMOBLAZE LAPTOP
# =========================

def scrape_laptops():
    print("\n--- 3-TASK: Demoblaze Laptop Scraping ---")

    base_url = "https://www.demoblaze.com/"
    response = requests.get(base_url)
    soup = BeautifulSoup(response.text, "html.parser")

    laptops_data = []

    # Laptops bo'limiga o'tish
    laptops_link = soup.find("a", onclick="byCat('notebook')")
    requests.get(base_url)  # sahifa yuklanishi uchun

    # Demoblaze AJAX ishlatadi, oddiy requests bilan 1-sahifadagi elementlar olinadi
    products = soup.find_all("div", class_="card-block")

    for product in products:
        name = product.find("h4").text.strip()
        price = product.find("h5").text.strip()
        description = product.find("p").text.strip()

        laptops_data.append({
            "name": name,
            "price": price,
            "description": description
        })

    # JSON saqlash
    with open("laptops.json", "w", encoding="utf-8") as f:
        json.dump(laptops_data, f, indent=4, ensure_ascii=False)

    print("Laptoplar JSON faylga saqlandi.")


# =========================
# MAIN FUNCTION
# =========================

if __name__ == "__main__":
    create_jobs_db()
    weather_task()
    scrape_jobs()
    filter_and_export(location="Remote")  # misol uchun
    scrape_laptops()
