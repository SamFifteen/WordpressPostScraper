# 📰 WordPress Post Scraper

This Python script scrapes blog post data from a WordPress `post-sitemap.xml` file. It collects metadata and content from each post and exports the results to an Excel spreadsheet.

---

## 🚀 Features

- Extracts:
  - Post Title
  - Post Content (Plaintext and HTML)
  - Post Date
  - Post Author
  - Meta Title
  - Meta Description (`og:description`)
  - Meta Keywords (`og:keywords`)
  - URL
  - Featured Image (`og:image`)
  - Additional Images (as JSON array)
- Skips non-HTML URLs (e.g. image or PDF links)
- Command-line interface (CLI) support
- Saves data to `wordpress_posts.xlsx`

---

## 📦 Requirements

Python 3.7+

Install dependencies:

```bash
pip3 install -r requirements.txt