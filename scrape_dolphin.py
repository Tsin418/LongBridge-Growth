"""Lightweight scrape - just capture API responses from initial page load."""
import json
import re
import sys
import time
from datetime import datetime, timezone

from playwright.sync_api import sync_playwright

PROFILE_URL = "https://longbridge.com/zh-CN/profiles/2106669"
OUTPUT_FILE = "/Users/chenhaoyang/Desktop/LongBridge/all_articles.json"


def process_activity(a):
    """Extract article info from an activity."""
    targets = a.get("targets", [])
    for t in targets:
        if isinstance(t, dict) and "Article" in t.get("_type", ""):
            ts = int(a.get("created_at", 0))
            dt = datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
            desc = re.sub(r"<[^>]+>", "", t.get("description_html", ""))
            return {
                "article_id": t.get("id"),
                "activity_id": a.get("id"),
                "title": t.get("title", ""),
                "description": desc,
                "published_at": dt,
                "timestamp": ts,
                "detail_url": t.get("detail_url", ""),
                "likes_count": t.get("likes_count", 0),
                "comments_count": t.get("comments_count", 0),
                "shares_count": t.get("shares_count", 0),
                "heat": t.get("heat", 0),
                "pin": t.get("pin", False),
            }
    return None


def extract_ssr_articles(html):
    """Extract from SSR __NEXT_DATA__."""
    scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, re.DOTALL)
    results = []
    for s in scripts:
        if len(s) > 10000:
            try:
                data = json.loads(s)
                activities = data.get("props", {}).get("pageProps", {}).get("initActivities", [])
                for a in activities:
                    article = process_activity(a)
                    if article:
                        results.append(article)
            except (json.JSONDecodeError, KeyError, TypeError):
                continue
    return results


def main():
    all_articles = {}
    api_responses = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
            ),
            viewport={"width": 1280, "height": 800},
        )
        page = context.new_page()

        def handle_response(response):
            url = response.url
            if "/v2/social/profiles/2106669/activities" in url:
                try:
                    body = response.json()
                    api_responses.append(body)
                except Exception:
                    pass

        page.on("response", handle_response)

        print("Loading page...")
        try:
            page.goto(PROFILE_URL, wait_until="domcontentloaded", timeout=30000)
        except Exception:
            print("domcontentloaded timed out, continuing with what we have...")

        # Wait for API calls
        time.sleep(5)

        # Also try to extract from initial HTML
        html = page.content()
        for a in extract_ssr_articles(html):
            all_articles[a["article_id"]] = a

        print(f"From SSR HTML: {len(all_articles)} articles")

        # Process API responses
        for resp in api_responses:
            if isinstance(resp, dict):
                activities = resp.get("data", resp.get("activities", []))
                if isinstance(activities, list):
                    for a in activities:
                        article = process_activity(a)
                        if article:
                            all_articles[article["article_id"]] = article
                # data might be wrapped
                if "data" in resp and isinstance(resp["data"], dict):
                    activities = resp["data"].get("list", resp["data"].get("activities", []))
                    if isinstance(activities, list):
                        for a in activities:
                            article = process_activity(a)
                            if article:
                                all_articles[article["article_id"]] = article

        print(f"After API responses: {len(all_articles)} articles")

        api_responses.clear()

        # Now scroll to get more
        print("Scrolling for more articles...")
        for i in range(30):
            prev = len(all_articles)
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            time.sleep(3)

            for resp in api_responses:
                if isinstance(resp, dict):
                    activities = resp.get("data", resp.get("activities", []))
                    if isinstance(activities, list):
                        for a in activities:
                            article = process_activity(a)
                            if article:
                                all_articles[article["article_id"]] = article
                    if "data" in resp and isinstance(resp["data"], dict):
                        activities = resp["data"].get("list", resp["data"].get("activities", []))
                        if isinstance(activities, list):
                            for a in activities:
                                article = process_activity(a)
                                if article:
                                    all_articles[article["article_id"]] = article
            api_responses.clear()

            now = len(all_articles)
            if now == prev:
                print(f"  Scroll {i+1}: no new articles")
                break
            print(f"  Scroll {i+1}: {now} articles (+{now - prev})")

        browser.close()

    # Sort by timestamp
    articles_list = sorted(all_articles.values(), key=lambda x: x["timestamp"], reverse=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(articles_list, f, ensure_ascii=False, indent=2)

    print(f"\nTotal: {len(articles_list)} articles saved to {OUTPUT_FILE}")
    for a in articles_list[:5]:
        print(f"  [{a['published_at']}] {a['title'][:60]} | L:{a['likes_count']} C:{a['comments_count']} S:{a['shares_count']}")


if __name__ == "__main__":
    main()
