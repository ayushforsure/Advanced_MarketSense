import anthropic
import json
import time
import os
import socket
import feedparser
from datetime import datetime

# ─────────────────────────────────────────
# SETUP
# ─────────────────────────────────────────

client = anthropic.Anthropic(api_key="")

socket.setdefaulttimeout(10)

# ─────────────────────────────────────────
# ALL NEWS SOURCES
# ─────────────────────────────────────────

feeds = {
    "Economic Times Markets":   "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms",
    "Economic Times Economy":   "https://economictimes.indiatimes.com/news/economy/rssfeeds/1373380680.cms",
    "Moneycontrol":             "https://www.moneycontrol.com/rss/latestnews.xml",
    "Mint Markets":             "https://www.livemint.com/rss/markets",
    "Mint Economy":             "https://www.livemint.com/rss/economy",
    "The Hindu Business":       "https://www.thehindu.com/business/feeder/default.rss",
    "NDTV Profit":              "https://feeds.feedburner.com/ndtvprofit-latest",
    "BBC Business":             "https://feeds.bbci.co.uk/news/business/rss.xml",
    "BBC World":                "https://feeds.bbci.co.uk/news/world/rss.xml",
    "CNBC World":               "https://www.cnbc.com/id/100003114/device/rss/rss.html",
    "Yahoo Finance":            "https://finance.yahoo.com/news/rssindex",
    "MarketWatch":              "https://feeds.marketwatch.com/marketwatch/topstories/",
    "Al Jazeera":               "https://www.aljazeera.com/xml/rss/all.xml",
    "Mining.com":               "https://www.mining.com/feed/",
    "Oil Price":                "https://oilprice.com/rss/main",
}

# ─────────────────────────────────────────
# LAYER 1 — LOOSE FILTER
# Only removes OBVIOUSLY irrelevant content
# Casts wide net to miss nothing important
# ─────────────────────────────────────────

noise_keywords = [
    # Entertainment
    "bollywood", "hollywood", "celebrity", "actor", "actress",
    "movie review", "box office", "film",

    # Sports
    "cricket", "ipl", "football", "tennis", "fifa",
    "world cup", "olympics", "sports",

    # Lifestyle
    "recipe", "cooking", "travel guide", "fashion",
    "beauty", "lifestyle", "dating", "relationship",
    "weight loss", "fitness tip", "diet",

    # Spam
    "horoscope", "astrology", "zodiac",
    "sponsored", "advertisement",
    "intraday tip", "buy now", "sell now",
    "whatsapp tip", "telegram tip",
]

def loose_filter(title, summary):
    text = (title + " " + summary).lower()
    for noise in noise_keywords:
        if noise in text:
            return False
    return True

# ─────────────────────────────────────────
# LAYER 2 — AI PROCESSING
# Filters + categorizes + summarizes
# ─────────────────────────────────────────

def ai_process(title, summary):
    try:
        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": f"""You are a financial news analyst for Indian retail stock market investors.

First decide if this news is relevant to stock market investors.
If NOT relevant respond with exactly: {{"relevant": false}}

If relevant respond in EXACTLY this JSON format:
{{
    "relevant": true,
    "category": "geopolitical OR commodity OR sector",
    "impact": "bullish OR bearish OR neutral",
    "keypoints": [
        "First key point under 15 words",
        "Second key point under 15 words",
        "Third key point under 15 words"
    ],
    "affected_commodities": [],
    "affected_sectors": []
}}

Category rules:
- geopolitical: world events, politics, wars, sanctions, trade deals
- commodity: gold, silver, oil, metals, agriculture prices
- sector: specific industries, Indian/global companies, banking, IT

Impact rules:
- bullish: positive for stock markets
- bearish: negative for stock markets
- neutral: mixed or unclear impact

Affected commodities — only from this list if directly relevant:
crude-oil, gold, silver, natural-gas, copper, zinc, aluminium, coal, platinum, lithium

Affected sectors — only from this list if directly relevant:
Energy, Auto, Banking, IT, Pharma, Metal, FMCG, Realty, Telecom, Agriculture

News Title: {title}
News Summary: {summary}

Respond ONLY with JSON. No explanation. No markdown."""
                }
            ]
        )

        response_text = message.content[0].text.strip()

        # Clean response
        if response_text.startswith("```"):
            response_text = response_text.split("```")[1]
            if response_text.startswith("json"):
                response_text = response_text[4:]

        result = json.loads(response_text)
        return result

    except json.JSONDecodeError:
        print(f"   ❌ JSON parse error")
        return None
    except Exception as e:
        print(f"   ❌ API error: {e}")
        return None

# ─────────────────────────────────────────
# FETCH FRESH NEWS
# ─────────────────────────────────────────

def fetch_news():
    all_news = []
    seen_titles = set()

    for source_name, feed_url in feeds.items():
        try:
            feed = feedparser.parse(feed_url)
            count = 0

            for entry in feed.entries[:10]:
                title   = entry.title   if hasattr(entry, 'title')   else ""
                summary = entry.summary if hasattr(entry, 'summary') else ""
                link    = entry.link    if hasattr(entry, 'link')    else ""

                # Skip duplicates
                clean_title = title.lower().strip()
                is_duplicate = False
                for seen in seen_titles:
                    words1 = set(clean_title.split())
                    words2 = set(seen.split())
                    if len(words1) > 0:
                        similarity = len(words1 & words2) / len(words1)
                        if similarity > 0.7:
                            is_duplicate = True
                            break

                if not is_duplicate and loose_filter(title, summary):
                    seen_titles.add(clean_title)
                    all_news.append({
                        "title":      title,
                        "summary":    summary[:500],
                        "link":       link,
                        "source":     source_name,
                        "fetched_at": datetime.now().strftime("%d %b %Y %H:%M")
                    })
                    count += 1

            print(f"✅ {source_name} — {count} articles")

        except Exception as e:
            print(f"❌ {source_name} failed — {e}")

    return all_news

# ─────────────────────────────────────────
# LOAD CACHE
# Already processed articles — never pay twice
# ─────────────────────────────────────────

def load_cache():
    if os.path.exists("processed_news.json"):
        with open("processed_news.json", "r", encoding="utf-8") as f:
            existing = json.load(f)
            # Return set of already processed links
            return {item['link'] for item in existing}, existing
    return set(), []

# ─────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────

def main():
    print("=" * 60)
    print("🚀 Market News AI Processor")
    print("=" * 60)

    # Step 1 — Fetch fresh news
    print("\n📡 Step 1 — Fetching news from all sources...")
    raw_news = fetch_news()
    print(f"\n📰 Total after loose filter: {len(raw_news)}")

    # Step 2 — Load cache
    print("\n💾 Step 2 — Loading cache...")
    cached_links, existing_processed = load_cache()
    print(f"✅ Already processed: {len(cached_links)} articles")

    # Step 3 — Find only NEW articles
    new_articles = [
        item for item in raw_news
        if item['link'] not in cached_links
    ]
    print(f"🆕 New articles to process: {len(new_articles)}")

    if len(new_articles) == 0:
        print("\n✅ No new articles — dashboard is up to date!")
        return

    # Step 4 — AI process new articles
    print(f"\n🤖 Step 3 — AI processing {len(new_articles)} new articles...")
    print(f"💰 Estimated cost: ${len(new_articles) * 0.0014:.4f} (₹{len(new_articles) * 0.0014 * 83:.1f})\n")

    newly_processed = []
    skipped = 0

    for i, item in enumerate(new_articles):
        print(f"[{i+1}/{len(new_articles)}] {item['title'][:60]}...")

        result = ai_process(item['title'], item['summary'])

        if result is None:
            print(f"   ❌ Failed")
            continue

        # Check if AI says not relevant
        if not result.get('relevant', True):
            print(f"   ⏭️ Not relevant — skipped")
            skipped += 1
            continue

        # Build processed item
        processed_item = {
            "title":                item['title'],
            "link":                 item['link'],
            "source":               item['source'],
            "fetched_at":           item['fetched_at'],
            "category":             result.get('category', 'geopolitical'),
            "impact":               result.get('impact', 'neutral'),
            "keypoints":            result.get('keypoints', []),
            "affected_commodities": result.get('affected_commodities', []),
            "affected_sectors":     result.get('affected_sectors', []),
        }

        newly_processed.append(processed_item)
        print(f"   ✅ {result['category']} | {result['impact']} | {len(result.get('keypoints', []))} keypoints")

        # Wait to avoid rate limiting
        time.sleep(0.3)

    # Step 5 — Merge new + existing and save
    print(f"\n💾 Step 4 — Saving results...")

    # Put newest articles first
    all_processed = newly_processed + existing_processed

    # Keep only latest 200 articles
    all_processed = all_processed[:200]

    with open("processed_news.json", "w", encoding="utf-8") as f:
        json.dump(all_processed, f, indent=4, ensure_ascii=False)

    # Summary
    print("\n" + "=" * 60)
    print("🎉 DONE!")
    print("=" * 60)
    print(f"🆕 New articles processed:  {len(newly_processed)}")
    print(f"⏭️  Skipped (not relevant):  {skipped}")
    print(f"💾 Total in dashboard:       {len(all_processed)}")
    print(f"💰 Cost this run:            ${len(newly_processed) * 0.0014:.4f} (₹{len(newly_processed) * 0.0014 * 83:.1f})")
    print(f"📄 Saved to processed_news.json")

main()