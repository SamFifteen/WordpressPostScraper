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
```

Or manually:

```bash
pip3 install requests beautifulsoup4 pandas openpyxl lxml
```

---

## 🛠 Usage

```bash
python3 scrape.py https://www.example.com/post-sitemap.xml
```

The output file `wordpress_posts.xlsx` will be saved in the working directory.

---

## 📁 Output Structure

Each row in the spreadsheet contains data for a single post. The `Additional Images` column is a JSON array of all images found in the post content, excluding the featured image.

---

## ⚙ Configuration

You can adjust:

- `DELAY`: Throttle time between requests (seconds)
- HTML content class: update `entry-content` if your theme uses a different class name

---

## 📌 Notes

- This script ignores any sitemap entries that are not actual blog posts (e.g. images or attachments).
- `data:image/...` placeholders are filtered from the image list.
- The scraper uses a basic `User-Agent` header; you may customize it to match your needs.

---

## 📄 License

MIT – feel free to use and modify.