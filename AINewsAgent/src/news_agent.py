import os
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests
from dotenv import load_dotenv

BASE_URL = "https://newsapi.org/v2/top-headlines"

COUNTRIES = [
    "us", "gb", "in", "ca", "au",
    "de", "fr", "jp", "kr", "sg"
]

COUNTRY_NAMES = {
    "us": "United States",
    "gb": "United Kingdom",
    "in": "India",
    "ca": "Canada",
    "au": "Australia",
    "de": "Germany",
    "fr": "France",
    "jp": "Japan",
    "kr": "South Korea",
    "sg": "Singapore",
}

OUTPUT_FILE = Path("output/AI_News_Top10.xlsx")


def get_api_key():
    load_dotenv()
    key = os.getenv("NEWS_API_KEY")
    print(key)
    
    if not key:
        raise RuntimeError(
            "NEWS_API_KEY is missing. Add it to the .env file."
        )
    return key


def fetch_source_metadata(api_key):
    """Return source_id -> {country, category, name}."""
    url = "https://newsapi.org/v2/top-headlines/sources"
    response = requests.get(url, params={"apiKey": api_key}, timeout=30)
    response.raise_for_status()
    print(response)
    
    data = response.json()
    if data.get("status") != "ok":
        raise RuntimeError(data.get("message", "Unable to retrieve sources"))

    metadata = {}
    for source in data.get("sources", []):
        metadata[source["id"]] = {
            "name": source.get("name", ""),
            "country": source.get("country", ""),
            "category": source.get("category", "general"),
        }
    return metadata


def fetch_country_headlines(api_key, country_code, page_size=5):
    """Get current top headlines for one country."""
    params = {
        "apiKey": api_key,
        "country": country_code,
        "pageSize": page_size,
    }

    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if data.get("status") != "ok":
        raise RuntimeError(
            f"{country_code}: {data.get('message', 'News API error')}"
        )

    return data.get("articles", [])


def build_news_table(api_key):
    source_metadata = fetch_source_metadata(api_key)
    records = []
    seen_urls = set()

    for country_code in COUNTRIES:
        try:
            articles = fetch_country_headlines(
                api_key, country_code, page_size=5
            )
        except requests.RequestException as exc:
            print(f"Warning: unable to retrieve {country_code}: {exc}")
            continue

        for article in articles:
            url = article.get("url")
            if not url or url in seen_urls:
                continue

            source = article.get("source") or {}
            source_id = source.get("id")
            meta = source_metadata.get(source_id, {})

            published_at = article.get("publishedAt", "")
            try:
                published_dt = datetime.fromisoformat(
                    published_at.replace("Z", "+00:00")
                )
            except ValueError:
                published_dt = datetime.min.replace(tzinfo=timezone.utc)

            records.append({
                "Title": article.get("title", ""),
                "Source": source.get("name", ""),
                "Source Country": COUNTRY_NAMES.get(
                    meta.get("country", country_code),
                    meta.get("country", country_code).upper()
                ),
                "Category": meta.get("category", "general").title(),
                "Published (UTC)": published_dt.strftime("%Y-%m-%d %H:%M:%S"),
                "Author": article.get("author") or "",
                "Description": article.get("description") or "",
                "URL": url,
                "_published_dt": published_dt,
            })
            seen_urls.add(url)

    if not records:
        raise RuntimeError("No news articles were returned.")

    # Sort newest first, then keep 10.
    records.sort(key=lambda x: x["_published_dt"], reverse=True)
    records = records[:10]

    for record in records:
        record.pop("_published_dt", None)

    return pd.DataFrame(records)


def save_to_excel(df):
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Top 10 News", index=False)

        worksheet = writer.sheets["Top 10 News"]
        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        widths = {
            "A": 55, "B": 25, "C": 20, "D": 18,
            "E": 22, "F": 25, "G": 70, "H": 80
        }
        for column, width in widths.items():
            worksheet.column_dimensions[column].width = width


def main():
    print("=== AI News Agent ===")
    print("Reading current top headlines...")

    api_key = get_api_key()
    df = build_news_table(api_key)
    save_to_excel(df)

    print(f"\nSaved {len(df)} articles to: {OUTPUT_FILE}")
    print("\nTop 10:")
    print(df[["Title", "Source", "Source Country", "Category"]].to_string(index=False))


if __name__ == "__main__":
    main()
