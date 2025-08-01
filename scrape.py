import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import time

# --- Config ---
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ScraperBot/1.0)"}
DELAY = 1  # polite delay in seconds between requests

# --- Helper Functions ---
def fetch_sitemap_urls(sitemap_url):
    response = requests.get(sitemap_url, headers=HEADERS)
    soup = BeautifulSoup(response.content, "xml")
    urls = [loc.text for loc in soup.find_all("loc")]
    return urls

def scrape_post(url):
    # Skip if URL looks like it's a file (image, PDF, etc.)
    if any(url.lower().endswith(ext) for ext in [".jpg", ".jpeg", ".png", ".gif", ".webp", ".pdf"]):
        print(f"Skipping non-HTML content: {url}")
        return None

    try:
        response = requests.get(url, headers=HEADERS)
        content_type = response.headers.get("Content-Type", "")
        if "text/html" not in content_type:
            print(f"Skipping non-HTML URL: {url} (Content-Type: {content_type})")
            return None

        soup = BeautifulSoup(response.content, "html.parser")

        # Post content and HTML
        content_div = soup.find("div", class_="entry-content")
        content_plain = content_div.get_text(strip=True, separator="\n") if content_div else ""
        content_html = str(content_div) if content_div else ""

        # Metadata
        title = soup.find("h1").get_text(strip=True) if soup.find("h1") else ""
        meta_title = soup.find("meta", property="og:title") or soup.find("meta", attrs={"name": "title"})
        meta_description = soup.find("meta", property="og:description")
        meta_keywords = soup.find("meta", property="og:keywords")
        og_image = soup.find("meta", property="og:image")

        # Author and date
        author = soup.find(rel="author")
        post_date = soup.find("time")
        author_name = author.get_text(strip=True) if author else ""
        date_published = post_date.get("datetime") if post_date else ""

        # Featured and additional images
        image_tags = content_div.find_all("img") if content_div else []
        all_images = [
            img.get("src") for img in image_tags
            if img.get("src") and img.get("src").startswith("http")
        ]

        featured_image_url = og_image["content"] if og_image else ""

        return {
            "Post Title": title,
            "Post Content (Plain)": content_plain,
            "Post Content (HTML)": content_html,
            "Post Date": date_published,
            "Post Author": author_name,
            "Meta Title": meta_title["content"] if meta_title else "",
            "Meta Description": meta_description["content"] if meta_description else "",
            "Meta Keywords": meta_keywords["content"] if meta_keywords else "",
            "URL": url,
            "Featured Image": featured_image_url
        }

    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return None

# --- Main Execution ---
import argparse

def main():
    parser = argparse.ArgumentParser(description="Scrape a WordPress sitemap.")
    parser.add_argument("sitemap_url", help="URL of the WordPress post sitemap (e.g., https://example.com/post-sitemap.xml)")
    args = parser.parse_args()

    urls = fetch_sitemap_urls(args.sitemap_url)
    print(f"Found {len(urls)} URLs in sitemap.")

    scraped_data = []
    for idx, url in enumerate(urls, 1):
        print(f"[{idx}/{len(urls)}] Scraping: {url}")
        post_data = scrape_post(url)
        if post_data:
            scraped_data.append(post_data)
        time.sleep(DELAY)

    df = pd.DataFrame(scraped_data)
    df.to_excel("wordpress_posts.xlsx", index=False)
    print("Saved data to wordpress_posts.xlsx")

if __name__ == "__main__":
    main()