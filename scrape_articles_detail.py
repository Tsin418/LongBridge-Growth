"""Scrape full article content from m.lbctrl.com mobile pages."""
import json
import re
import time
import os

import requests
from bs4 import BeautifulSoup

ARTICLES = [
    {
        "article_id": "41771513",
        "title": "从白日梦到万贯金 SpaceX 真那么科幻",
        "file_prefix": "2026-06-12_spacex_scifi",
        "published_at": "2026-06-12 13:10:01",
        "likes": 50, "comments": 21, "shares": 94,
    },
    {
        "article_id": "41626891",
        "title": "沃尔玛里的 Costco 山姆养成的套路与反套路",
        "file_prefix": "2026-06-09_walmart_sams_club",
        "published_at": "2026-06-09 11:08:22",
        "likes": 29, "comments": 10, "shares": 29,
    },
    {
        "article_id": "41908974",
        "title": "被浑水盯上的 SoFi 真金科新贵 or 高科技噱头",
        "file_prefix": "2026-06-16_sofi_muddy_waters",
        "published_at": "2026-06-16 08:35:19",
        "likes": 18, "comments": 3, "shares": 8,
    },
]

BASE_DIR = "/Users/chenhaoyang/Desktop/LongBridge/dolphin-overseas-content-growth/source_articles"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1"
}


def scrape_mobile_article(article_id):
    """Scrape article from m.lbctrl.com."""
    url = f"https://m.lbctrl.com/social/{article_id}"
    print(f"  Fetching: {url}")
    resp = requests.get(url, headers=HEADERS, timeout=30)
    resp.encoding = 'utf-8'
    html = resp.text

    # Extract gon data (initial state)
    gon_match = re.search(r'gon\.exportData\s*=\s*({.*?});', html, re.DOTALL)
    gon = {}
    if gon_match:
        try:
            gon = json.loads(gon_match.group(1))
        except json.JSONDecodeError:
            pass

    # Extract hashtags
    hashtags_match = re.search(r'gon\.hashtags\s*=\s*(\[.*?\]);', html, re.DOTALL)
    hashtags = []
    if hashtags_match:
        try:
            hashtags = json.loads(hashtags_match.group(1))
        except json.JSONDecodeError:
            pass

    # Parse article content with BeautifulSoup
    soup = BeautifulSoup(html, 'html.parser')
    article_elem = soup.select_one('article.news-main') or soup.select_one('.news-main')

    content_html = ""
    content_text = ""
    images = []

    if article_elem:
        content_html = str(article_elem)
        # Extract images
        for img in article_elem.find_all('img'):
            src = img.get('src', '')
            if src:
                images.append(src)
        # Extract text paragraphs
        paragraphs = []
        for p in article_elem.find_all(['p', 'h2', 'h3', 'blockquote']):
            text = p.get_text(strip=True)
            if text and len(text) > 5:
                paragraphs.append(text)
        content_text = '\n\n'.join(paragraphs)
    else:
        # Fallback: try to get text from body
        body = soup.find('body')
        if body:
            content_text = body.get_text()[:10000]

    # Extract title
    title_elem = soup.select_one('h1') or soup.select_one('.article-title')
    title = title_elem.get_text(strip=True) if title_elem else ""

    return {
        "title": title,
        "content_text": content_text,
        "content_html": content_html[:50000],
        "images": images,
        "hashtags": hashtags,
        "gon_meta": gon,
    }


def main():
    os.makedirs(f"{BASE_DIR}/raw", exist_ok=True)
    os.makedirs(f"{BASE_DIR}/metadata", exist_ok=True)

    for i, article in enumerate(ARTICLES):
        print(f"\n[{i+1}/3] {article['title'][:60]}")

        data = scrape_mobile_article(article["article_id"])

        # Save raw article
        raw_file = f"{BASE_DIR}/raw/{article['file_prefix']}_original.json"
        output = {
            **article,
            "source_url": f"https://m.lbctrl.com/social/{article['article_id']}",
            "longbridge_url": f"https://longbridge.com/zh-CN/profiles/2106669",
            "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "scraped_content": data,
        }
        with open(raw_file, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)

        text_len = len(data.get("content_text", ""))
        img_count = len(data.get("images", []))
        print(f"  Text: {text_len} chars | Images: {img_count}")
        print(f"  Saved: {raw_file}")

        # Create metadata file
        meta = create_metadata(article, data)
        meta_file = f"{BASE_DIR}/metadata/{article['file_prefix']}_metadata.md"
        with open(meta_file, "w", encoding="utf-8") as f:
            f.write(meta)
        print(f"  Metadata: {meta_file}")


def create_metadata(article, data):
    """Create metadata markdown file."""
    title = article["title"]
    text = data.get("content_text", "")
    hashtags = data.get("hashtags", [])

    # Simple keyword extraction
    words = text[:2000]
    companies = []
    for c in ["SpaceX", "Starlink", "SoFi", "Walmart", "Costco", "Sam's Club", "浑水", "Muddy Waters",
              "甲骨文", "Oracle", "博通", "Broadcom", "Lululemon", "Amazon", "NASA"]:
        if c.lower() in words.lower():
            companies.append(c)

    # Platform fit assessment
    platform_fit = {
        "substack": "YES" if len(text) > 1000 else "MAYBE",
        "linkedin": "YES",
        "reddit": "YES" if any(c in ["SpaceX", "SoFi", "Walmart", "Costco"] for c in companies) else "MAYBE",
    }

    return f"""# Metadata: {title}

- **Source Article ID**: {article['article_id']}
- **Original URL**: https://m.lbctrl.com/social/{article['article_id']}
- **Author**: 海豚研究 (Dolphin Research)
- **Published At**: {article['published_at']}
- **Scraped At**: {time.strftime('%Y-%m-%d %H:%M:%S')}
- **Original Language**: zh-CN

## Core Info
- **Companies/Topics**: {', '.join(companies) if companies else 'TBD'}
- **Article Type**: TBD (deep dive / earnings review / macro / news roundup)
- **Hashtags**: {', '.join(h.get('name', '') for h in hashtags) if hashtags else 'N/A'}

## Platform Fit Assessment
- **Substack**: {platform_fit['substack']}
- **LinkedIn**: {platform_fit['linkedin']}
- **Reddit**: {platform_fit['reddit']}

## Core Thesis (to be filled manually)
- TBD

## Key Evidence (to be filled manually)
- TBD

## Compliance Notes
- [ ] No direct investment advice in original
- [ ] Data is sourced from public filings / reports
- [ ] Authorization status: PENDING

## Engagement (from profile page)
- Likes: {article['likes']}
- Comments: {article['comments']}
- Shares: {article['shares']}
"""


if __name__ == "__main__":
    main()
