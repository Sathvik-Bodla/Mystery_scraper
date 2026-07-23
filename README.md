# 📚 Mystery Books Web Scraper

A Python web scraping project that extracts book information from the **Mystery** category of the Books to Scrape website. The scraper collects data from the **1st** and **3rd** pages and saves the results into a clean CSV file.

## 🚀 Features

- Scrapes data from the Mystery category
- Extracts:
  - 📖 Book Title
  - 💲 Price
  - 📦 Availability
  - ⭐ Rating
  - 🔗 Product URL
- Scrapes multiple pages (Page 1 & Page 3)
- Saves data into a CSV file
- Simple and beginner-friendly Python code

## 🛠️ Technologies Used

- Python 3
- Requests
- BeautifulSoup4
- Pandas

## 📂 Project Structure

```
Mystery-Books-Scraper/
│── mystery_scraper.py
│── mystery_books.csv
│── README.md
```

## 📦 Installation

1. Clone the repository

```bash
git clone https://github.com/your-username/Mystery-Books-Scraper.git
```

2. Navigate to the project folder

```bash
cd Mystery-Books-Scraper
```

3. Install the required libraries

```bash
pip install requests beautifulsoup4 pandas
```

## ▶️ Run the Project

Execute the Python script:

```bash
python mystery_scraper.py
```

After execution, a file named **mystery_books.csv** will be created containing the scraped book data. The script scrapes the Mystery category pages and writes the collected information to a CSV file. :contentReference[oaicite:0]{index=0}

## 📄 Output

Example CSV columns:

| Page | Title | Price | Availability | Rating | Product URL |
|------|-------|-------|--------------|--------|-------------|

## 🌐 Website Used

Books to Scrape

https://books.toscrape.com/

> This website is intended for practicing web scraping.

## 📸 Sample Output

```
Page,Title,Price,Availability,Rating,Product URL
index.html,Sharp Objects,£47.82,In stock,Four,...
...
```

## 🎯 Learning Outcomes

- Web scraping using Requests
- Parsing HTML with BeautifulSoup
- Data extraction
- Data cleaning
- Exporting data using Pandas
- Working with CSV files

## 👨‍💻 Author

**Sathvik Bodla**

Computer Science Student | Python Enthusiast | Aspiring Software Engineer

---

⭐ If you found this project helpful, consider giving it a star!
