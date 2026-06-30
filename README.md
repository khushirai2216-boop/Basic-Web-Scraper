# Basic Web Scraper 🌐

A Python web scraper that extracts headlines and links from any website.
Built as **Task 4** for **Saiket Systems Python Development Internship**.

---

## 📸 Project Preview

### Demo - Web Scraper in Action
![Demo](screenshots/1_demo.gif)

### Code Structure
![Code](screenshots/2_code.png)

### Website Input
![Input](screenshots/3_input.png)

### Headlines Extracted
![Headlines](screenshots/4_headlines.png)

### Links Extracted
![Links](screenshots/5_links.png)

---

## ✨ Features

✅ Download website content
✅ Extract headlines (h1, h2, h3 tags)
✅ Extract all links with URLs
✅ Display results in readable format
✅ Error handling for failed downloads
✅ User-friendly CLI interface

---

## 💻 How to Run

```bash
# Install dependencies
pip install requests beautifulsoup4

# Run the scraper
python basic_web_scraper.py
```

**Enter a website URL:** `quotes.toscrape.com`

---

## 📊 Example Output

```
============================================================
SIMPLE WEB SCRAPER
============================================================

Enter website URL: quotes.toscrape.com

Downloading: https://quotes.toscrape.com
Downloaded successfully!

Extracting Headlines
============================================================
HEADLINES FOUND
============================================================

1. Top 10 Most Famous Quotes
2. Best Quotes by Authors

Extracting Links
============================================================
LINKS FOUND
============================================================

1. Home
   URL: /

2. Login
   URL: /login

============================================================
SCRAPING COMPLETE
============================================================
```

---

## 🔑 Technologies Used

- **Python 3.x**
- **Requests** - Make HTTP requests
- **Beautiful Soup 4** - Parse HTML and extract data

---

## 📚 What I Learned

✅ Making HTTP requests with requests library
✅ Parsing HTML with Beautiful Soup
✅ Finding and extracting specific data from websites
✅ Handling network errors gracefully
✅ Building user-friendly CLI applications
✅ Working with structured data (dictionaries, lists)

---

## 🎯 Key Concepts

| Concept | What It Does |
|---------|-------------|
| `requests.get()` | Download website HTML |
| `BeautifulSoup()` | Parse HTML for searching |
| `find_all()` | Find multiple HTML elements |
| `get_text()` | Extract text from elements |
| `get('attribute')` | Extract attribute values (href, src, etc.) |

---

## 💡 Websites Safe to Scrape

✅ https://quotes.toscrape.com (Recommended - made for learning)
✅ https://books.toscrape.com
✅ https://news.ycombinator.com
✅ https://en.wikipedia.org

---

## 📄 License

MIT License - See LICENSE file for details

---

## 👨‍💼 About

Built as **Task 4** of **Saiket Systems Python Development Internship**

**Skills Demonstrated:**
- Web Scraping
- HTML Parsing
- API/HTTP Requests
- Data Extraction
- Error Handling
- Python Programming

---

## 🔗 Related Projects

- [Task 1: To-Do List Application](https://github.com/khushirai2216-boop/To-Do_List_app)
- [Task 2: Number Guessing Game](https://github.com/khushirai2216-boop/Number-Guessing-Game)
- [Task 3: File Handling Application](https://github.com/khushirai2216-boop/Basic-File-Handling)

---
