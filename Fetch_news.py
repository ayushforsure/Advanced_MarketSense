import feedparser
import json
import socket
from datetime import datetime

# If any website takes more than 10 seconds — skip it
socket.setdefaulttimeout(10)

# ─────────────────────────────────────────
# ALL NEWS SOURCES
# ─────────────────────────────────────────

feeds = {

    # 🇮🇳 INDIAN MARKETS
    "Economic Times Markets":   "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms",
    "Economic Times Economy":   "https://economictimes.indiatimes.com/news/economy/rssfeeds/1373380680.cms",
    "Moneycontrol":             "https://www.moneycontrol.com/rss/latestnews.xml",
    "Mint Markets":             "https://www.livemint.com/rss/markets",
    "Mint Economy":             "https://www.livemint.com/rss/economy",
    "The Hindu Business":       "https://www.thehindu.com/business/feeder/default.rss",
    "NDTV Profit":              "https://feeds.feedburner.com/ndtvprofit-latest",

    # 🌍 GLOBAL MARKETS
    "BBC Business":             "https://feeds.bbci.co.uk/news/business/rss.xml",
    "BBC World":                "https://feeds.bbci.co.uk/news/world/rss.xml",
    "CNBC World":               "https://www.cnbc.com/id/100003114/device/rss/rss.html",
    "Yahoo Finance":            "https://finance.yahoo.com/news/rssindex",
    "MarketWatch":              "https://feeds.marketwatch.com/marketwatch/topstories/",
    "Al Jazeera":               "https://www.aljazeera.com/xml/rss/all.xml",

    # 🛢️ COMMODITIES
    "Mining.com":               "https://www.mining.com/feed/",
    "Oil Price":                "https://oilprice.com/rss/main",

    # 🌍 GEOPOLITICAL
    "Foreign Policy":               "https://foreignpolicy.com/feed/",

}

# ─────────────────────────────────────────
# RELEVANT KEYWORDS — KEEP THESE
# ─────────────────────────────────────────

relevant_keywords = [

    # 🥇 COMMODITIES — METALS
    "gold", "silver", "copper", "zinc", "aluminium", "aluminum",
    "nickel", "lead", "tin", "steel", "iron ore", "platinum",
    "palladium", "lithium", "cobalt", "rare earth", "tungsten",
    "magnesium", "titanium", "manganese", "chromium",
    "precious metal", "base metal", "metal prices",
    "lme", "mcx metal", "comex",

    # 🛢️ COMMODITIES — ENERGY
    "crude oil", "crude", "brent", "wti", "oil price",
    "natural gas", "lng", "lpg", "petroleum",
    "opec", "opec+", "oil supply", "oil demand",
    "energy crisis", "fuel price", "petrol", "diesel",
    "refinery", "refining margin", "pipeline",
    "coal", "thermal coal", "coking coal",
    "solar energy", "wind energy", "renewable",
    "nuclear energy", "uranium",

    # 🌾 COMMODITIES — AGRICULTURE
    "wheat", "corn", "rice", "soybean", "sugar",
    "cotton", "coffee", "cocoa", "palm oil",
    "rubber", "fertilizer", "agri", "agriculture",
    "crop", "harvest", "monsoon", "rainfall",
    "food inflation", "food prices", "grain",
    "pulses", "edible oil", "oilseed",

    # 📈 INDIAN MARKETS
    "nifty", "sensex", "bse", "nse", "dalal street",
    "stock market", "share market", "equity market",
    "rally", "crash", "correction", "bull run", "bear market",
    "index", "indices", "benchmark",
    "midcap", "smallcap", "largecap",
    "futures", "options", "derivatives", "f&o",
    "circuit breaker", "upper circuit", "lower circuit",
    "52 week high", "52 week low",
    "market cap", "valuation", "pe ratio",
    "ipo", "fpo", "listing", "demat",
    "sebi", "fii", "dii", "fpi", "retail investor",
    "mutual fund", "etf", "sip", "nav",
    "rupee", "inr", "dollar", "forex reserve",
    "rbi", "reserve bank", "monetary policy",
    "repo rate", "reverse repo", "crr", "slr",
    "inflation", "cpi", "wpi", "iip",
    "gdp", "gva", "fiscal deficit", "current account",

    # 🌍 GLOBAL MARKETS
    "dow jones", "s&p 500", "nasdaq", "ftse",
    "nikkei", "hang seng", "shanghai", "dax",
    "wall street", "new york stock exchange",
    "federal reserve", "fed reserve", "fed rate",
    "ecb", "bank of england", "bank of japan",
    "central bank", "interest rate", "rate hike", "rate cut",
    "quantitative easing", "qe", "tapering",
    "tightening", "liquidity", "bond yield",
    "treasury yield", "10 year yield",
    "dollar index", "dxy", "yen", "euro", "pound",
    "emerging market", "global market",
    "world bank", "imf", "wto", "bis",

    # 🌍 GEOPOLITICS
    "war", "conflict", "military", "attack", "strike",
    "sanction", "embargo", "ban", "restriction",
    "tariff", "trade war", "trade deal", "free trade",
    "russia", "ukraine", "china", "usa", "taiwan",
    "middle east", "israel", "iran", "saudi arabia",
    "north korea", "south korea", "japan",
    "europe", "european union", "brexit",
    "nato", "g20", "g7", "brics", "quad",
    "geopolitical", "geopolitics", "diplomatic",
    "election", "government policy", "regime change",
    "coup", "protest", "civil unrest",
    "supply chain", "supply disruption",
    "semiconductor", "chip shortage", "tech war",

    # 🏢 INDIAN COMPANIES — LARGE CAP
    "reliance", "tata", "infosys", "wipro",
    "hdfc", "icici", "sbi", "axis bank", "kotak",
    "ongc", "ioc", "bpcl", "hpcl",
    "adani", "bajaj", "maruti", "mahindra",
    "hindustan unilever", "hul", "itc",
    "sun pharma", "dr reddy", "cipla", "divis",
    "bharti airtel", "airtel", "jio", "vodafone",
    "l&t", "larsen", "ntpc", "power grid",
    "coal india", "nmdc", "sail", "jsw",
    "asian paints", "pidilite", "berger",
    "titan", "tanishq", "kalyan jewellers",
    "zomato", "swiggy", "paytm", "nykaa",
    "avenue supermarts", "dmart", "trent",

    # 🌍 GLOBAL COMPANIES
    "apple", "microsoft", "google", "alphabet",
    "amazon", "meta", "nvidia", "tesla",
    "samsung", "tsmc", "intel", "amd",
    "jp morgan", "goldman sachs", "morgan stanley",
    "blackrock", "vanguard",
    "shell", "bp", "exxon", "chevron", "total",
    "rio tinto", "bhp", "glencore", "vale",

    # 💰 ECONOMY GENERAL
    "unemployment", "employment", "jobs report",
    "manufacturing", "industrial output", "pmi",
    "retail sales", "consumer spending",
    "trade deficit", "trade surplus", "exports", "imports",
    "foreign investment", "fdi", "venture capital",
    "startup", "unicorn", "ipo market",
    "debt", "deficit", "surplus",
    "budget", "union budget", "fiscal policy",
    "tax", "gst", "income tax", "corporate tax",
    "disinvestment", "privatisation", "nationalisation",
    "pm modi", "finance minister", "nirmala sitharaman",
    "economic survey", "rbi governor",

    # 📊 BANKING AND FINANCE
    "bank", "banking", "nbfc", "microfinance",
    "npa", "bad loan", "stressed asset",
    "credit growth", "loan growth", "deposit",
    "capital adequacy", "tier 1", "basel",
    "payment bank", "digital payment", "upi",
    "cryptocurrency", "bitcoin", "ethereum", "crypto",
    "blockchain", "defi", "cbdc",

]

# ─────────────────────────────────────────
# NOISE KEYWORDS — REMOVE THESE
# ─────────────────────────────────────────

noise_keywords = [

    # Broker spam
    "broker tip", "broking tip", "brokerage tip",
    "profit booking", "book profit", "book losses",
    "buy today", "sell today", "buy now", "sell now",
    "intraday tip", "intraday call", "intraday strategy",
    "multibagger", "penny stock", "dark horse stock",
    "sms alert", "whatsapp tip", "telegram tip",
    "target price achieved", "stop loss hit",

    # Promotional
    "sponsored", "advertisement", "promoted content",
    "subscribe now", "subscription offer",
    "loan offer", "credit card offer", "insurance plan",
    "best deal", "offer ends",
    "click here", "read more at",

    # Completely irrelevant
    "celebrity", "bollywood", "hollywood",
    "cricket", "ipl", "football", "tennis",
    "recipe", "cooking", "travel guide",
    "lifestyle", "fashion", "beauty",
    "horoscope", "astrology", "zodiac",
    "weight loss", "fitness tip", "diet plan",
    "movie review", "box office",
    "dating", "relationship advice",
    "weather forecast", "weather update",

]

# ─────────────────────────────────────────
# FUNCTIONS
# ─────────────────────────────────────────

def is_relevant(title, summary):
    text = (title + " " + summary).lower()

    # Remove if contains noise
    for noise in noise_keywords:
        if noise in text:
            return False

    # Keep if contains relevant keyword
    for keyword in relevant_keywords:
        if keyword in text:
            return True

    return False


def remove_duplicates(news_list):
    seen_titles = set()
    unique_news = []

    for item in news_list:
        clean_title = item["title"].lower().strip()
        is_duplicate = False

        for seen in seen_titles:
            words1 = set(clean_title.split())
            words2 = set(seen.split())
            if len(words1) > 0:
                similarity = len(words1 & words2) / len(words1)
                if similarity > 0.7:
                    is_duplicate = True
                    break

        if not is_duplicate:
            seen_titles.add(clean_title)
            unique_news.append(item)

    return unique_news


# ─────────────────────────────────────────
# MAIN — FETCH ALL NEWS
# ─────────────────────────────────────────

all_news = []
failed_sources = []

for source_name, feed_url in feeds.items():
    try:
        print(f"Fetching: {source_name}...")
        feed = feedparser.parse(feed_url, agent="Mozilla/5.0", request_headers={"Connection": "close"})

        count = 0
        for entry in feed.entries[:10]:
            title   = entry.title   if hasattr(entry, 'title')   else ""
            summary = entry.summary if hasattr(entry, 'summary') else ""
            link    = entry.link    if hasattr(entry, 'link')    else ""

            if is_relevant(title, summary):
                news_item = {
                    "id": len(all_news) + 1,
                    "title":      title,
                    "summary":    summary[:300],
                    "link":       link,
                    "source":     source_name,
                    "fetched_at": datetime.now().strftime("%d %b %Y %H:%M")
                }
                all_news.append(news_item)
                count += 1

        print(f"✅ {source_name} — {count} relevant articles found")

    except Exception as e:
        print(f"❌ {source_name} failed — {e}")
        failed_sources.append(source_name)


# ─────────────────────────────────────────
# REMOVE DUPLICATES
# ─────────────────────────────────────────

print(f"\n📰 Total before dedup: {len(all_news)}")
all_news = remove_duplicates(all_news)
print(f"✅ Total after dedup: {len(all_news)}")


# ─────────────────────────────────────────
# SAVE TO FILE
# ─────────────────────────────────────────

with open("news_data.json", "w", encoding="utf-8") as f:
    json.dump(all_news, f, indent=4, ensure_ascii=False)

print(f"\n🎉 News saved to news_data.json!")
print(f"📰 Total clean articles: {len(all_news)}")

if failed_sources:
    print(f"\n❌ Failed sources ({len(failed_sources)}):")
    for s in failed_sources:
        print(f"   • {s}")