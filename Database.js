// ═══════════════════════════════════════════════════════
// MARKETSENSE — DATABASE.JS
// Central data and utility functions
// Loaded by ALL pages before any other script
//
// PAGE LOAD ORDER (in every HTML file):
// <script src="database.js"></script>
// <script src="load_news.js"></script>  ← only on index.html
// ═══════════════════════════════════════════════════════


// ─────────────────────────────────────────
// MASTER COMPANY DATABASE
// ─────────────────────────────────────────

const masterCompanyDatabase = [

    // ⚡ ENERGY
    { id: "reliance",    name: "Reliance Industries", sector: "Energy",      nse: "RELIANCE",    keywords: ["reliance industries", "reliance", "ril", "mukesh ambani", "jamnagar"] },
    { id: "ongc",        name: "ONGC",                sector: "Energy",      nse: "ONGC",        keywords: ["ongc", "oil and natural gas"] },
    { id: "ioc",         name: "Indian Oil Corp",     sector: "Energy",      nse: "IOC",         keywords: ["indian oil corporation", "indian oil", "ioc"] },
    { id: "bpcl",        name: "BPCL",                sector: "Energy",      nse: "BPCL",        keywords: ["bharat petroleum", "bpcl"] },
    { id: "hpcl",        name: "HPCL",                sector: "Energy",      nse: "HPCL",        keywords: ["hindustan petroleum", "hpcl"] },
    { id: "ntpc",        name: "NTPC",                sector: "Energy",      nse: "NTPC",        keywords: ["ntpc"] },
    { id: "oilindia",    name: "Oil India",           sector: "Energy",      nse: "OIL",         keywords: ["oil india"] },
    { id: "powergrid",   name: "Power Grid",          sector: "Energy",      nse: "POWERGRID",   keywords: ["power grid corporation", "power grid"] },
    { id: "coalindia",   name: "Coal India",          sector: "Energy",      nse: "COALINDIA",   keywords: ["coal india"] },

    // 🏦 BANKING
    { id: "hdfc",        name: "HDFC Bank",           sector: "Banking",     nse: "HDFCBANK",    keywords: ["hdfc bank", "hdfcbank"] },
    { id: "icici",       name: "ICICI Bank",          sector: "Banking",     nse: "ICICIBANK",   keywords: ["icici bank", "icicibank"] },
    { id: "sbi",         name: "SBI",                 sector: "Banking",     nse: "SBIN",        keywords: ["state bank of india", "state bank", "sbi"] },
    { id: "axis",        name: "Axis Bank",           sector: "Banking",     nse: "AXISBANK",    keywords: ["axis bank", "axisbank"] },
    { id: "kotak",       name: "Kotak Bank",          sector: "Banking",     nse: "KOTAKBANK",   keywords: ["kotak mahindra bank", "kotak bank", "kotak"] },
    { id: "bajajfin",    name: "Bajaj Finance",       sector: "Banking",     nse: "BAJFINANCE",  keywords: ["bajaj finance", "bajaj fin"] },
    { id: "indusind",    name: "IndusInd Bank",       sector: "Banking",     nse: "INDUSINDBK",  keywords: ["indusind bank", "indusind"] },
    { id: "rblbank",    name: "RBL Bank",       sector: "Banking", nse: "RBLBANK",    keywords: ["rbl bank", "rblbank"] },
    { id: "pnb",        name: "PNB",            sector: "Banking", nse: "PNB",        keywords: ["punjab national bank", "pnb"] },
    { id: "bankofbaroda",name:"Bank of Baroda", sector: "Banking", nse: "BANKBARODA", keywords: ["bank of baroda", "bob bank"] },
    { id: "canarabank", name: "Canara Bank",    sector: "Banking", nse: "CANARABANK", keywords: ["canara bank"] },
    { id: "unionbank",  name: "Union Bank",     sector: "Banking", nse: "UNIONBANK",  keywords: ["union bank of india", "union bank"] },
    { id: "federalbank",name: "Federal Bank",  sector: "Banking", nse: "FEDERALBNK", keywords: ["federal bank"] },
    { id: "idfcfirst",  name: "IDFC First",    sector: "Banking", nse: "IDFCFIRSTB", keywords: ["idfc first bank", "idfc first"] },
    { id: "emirates",   name: "Emirates NBD",  sector: "Banking", nse: "N/A",        keywords: ["emirates nbd", "emirates bank"] },

    // 💻 IT
    { id: "tcs",         name: "TCS",                 sector: "IT",          nse: "TCS",         keywords: ["tata consultancy services", "tata consultancy", "tcs"] },
    { id: "infosys",     name: "Infosys",             sector: "IT",          nse: "INFY",        keywords: ["infosys", "infy"] },
    { id: "wipro",       name: "Wipro",               sector: "IT",          nse: "WIPRO",       keywords: ["wipro"] },
    { id: "hcl",         name: "HCL Tech",            sector: "IT",          nse: "HCLTECH",     keywords: ["hcl technologies", "hcl tech", "hcltech"] },
    { id: "techm",       name: "Tech Mahindra",       sector: "IT",          nse: "TECHM",       keywords: ["tech mahindra", "techm"] },
    { id: "ltimindtree", name: "LTIMindtree",         sector: "IT",          nse: "LTIM",        keywords: ["ltimindtree", "lti mindtree", "mindtree"] },

    // 🚗 AUTO
    { id: "maruti",      name: "Maruti Suzuki",       sector: "Auto",        nse: "MARUTI",      keywords: ["maruti suzuki", "maruti"] },
    { id: "tatamotors",  name: "Tata Motors",         sector: "Auto",        nse: "TATAMOTORS",  keywords: ["tata motors", "tatamotors", "jaguar land rover", "jlr"] },
    { id: "mahindra",    name: "Mahindra",            sector: "Auto",        nse: "M&M",         keywords: ["mahindra & mahindra", "mahindra and mahindra", "mahindra", "m&m"] },
    { id: "bajaj",       name: "Bajaj Auto",          sector: "Auto",        nse: "BAJAJ-AUTO",  keywords: ["bajaj auto"] },
    { id: "heromotocorp",name: "Hero MotoCorp",       sector: "Auto",        nse: "HEROMOTOCO",  keywords: ["hero motocorp", "hero moto"] },
    { id: "eichermotors",name: "Eicher Motors",       sector: "Auto",        nse: "EICHERMOT",   keywords: ["eicher motors", "royal enfield"] },

    // 💊 PHARMA
    { id: "sunpharma",   name: "Sun Pharma",          sector: "Pharma",      nse: "SUNPHARMA",   keywords: ["sun pharmaceutical", "sun pharma", "sunpharma"] },
    { id: "drreddy",     name: "Dr Reddy",            sector: "Pharma",      nse: "DRREDDY",     keywords: ["dr reddy", "dr. reddy", "drreddy"] },
    { id: "cipla",       name: "Cipla",               sector: "Pharma",      nse: "CIPLA",       keywords: ["cipla"] },
    { id: "divis",       name: "Divis Labs",          sector: "Pharma",      nse: "DIVISLAB",    keywords: ["divis laboratories", "divis labs", "divis"] },
    { id: "apollohosp",  name: "Apollo Hospitals",    sector: "Pharma",      nse: "APOLLOHOSP",  keywords: ["apollo hospitals", "apollo hosp"] },

    // 🔩 METAL
    { id: "tatasteel",   name: "Tata Steel",          sector: "Metal",       nse: "TATASTEEL",   keywords: ["tata steel", "tatasteel"] },
    { id: "jsw",         name: "JSW Steel",           sector: "Metal",       nse: "JSWSTEEL",    keywords: ["jsw steel", "jsw"] },
    { id: "hindalco",    name: "Hindalco",            sector: "Metal",       nse: "HINDALCO",    keywords: ["hindalco"] },
    { id: "vedanta",     name: "Vedanta",             sector: "Metal",       nse: "VEDL",        keywords: ["vedanta"] },
    { id: "sail",        name: "SAIL",                sector: "Metal",       nse: "SAIL",        keywords: ["steel authority of india", "sail"] },
    { id: "nmdc",        name: "NMDC",                sector: "Metal",       nse: "NMDC",        keywords: ["nmdc"] },

    // 🛒 FMCG
    { id: "hul",         name: "HUL",                 sector: "FMCG",        nse: "HINDUNILVR",  keywords: ["hindustan unilever", "hul"] },
    { id: "itc",         name: "ITC",                 sector: "FMCG",        nse: "ITC",         keywords: ["itc limited", "itc"] },
    { id: "nestle",      name: "Nestle",              sector: "FMCG",        nse: "NESTLEIND",   keywords: ["nestle india", "nestle"] },
    { id: "dabur",       name: "Dabur",               sector: "FMCG",        nse: "DABUR",       keywords: ["dabur india", "dabur"] },
    { id: "britannia",   name: "Britannia",           sector: "FMCG",        nse: "BRITANNIA",   keywords: ["britannia industries", "britannia"] },
    { id: "marico",      name: "Marico",              sector: "FMCG",        nse: "MARICO",      keywords: ["marico"] },

    // 📡 TELECOM
    { id: "airtel",      name: "Bharti Airtel",       sector: "Telecom",     nse: "BHARTIARTL",  keywords: ["bharti airtel", "airtel"] },
    { id: "jio",         name: "Jio",                 sector: "Telecom",     nse: "RELIANCE",    keywords: ["reliance jio", "jio platforms", "jio"] },
    { id: "vodafone",    name: "Vodafone Idea",       sector: "Telecom",     nse: "IDEA",        keywords: ["vodafone idea", "vi telecom"] },

    // 🏠 REALTY
    { id: "dlf",         name: "DLF",                 sector: "Realty",      nse: "DLF",         keywords: ["dlf limited", "dlf"] },
    { id: "godrej",      name: "Godrej Properties",   sector: "Realty",      nse: "GODREJPROP",  keywords: ["godrej properties", "godrej prop"] },
    { id: "oberoirealty",name: "Oberoi Realty",       sector: "Realty",      nse: "OBEROIRLTY",  keywords: ["oberoi realty"] },

    // 🌾 AGRICULTURE
    { id: "upl",         name: "UPL",                 sector: "Agriculture", nse: "UPL",         keywords: ["upl limited", "upl"] },
    { id: "coromandel",  name: "Coromandel Intl",     sector: "Agriculture", nse: "COROMANDEL",  keywords: ["coromandel international", "coromandel"] },

];


// ─────────────────────────────────────────
// detectCompanies()
// Input: news title + summary (strings)
// Output: array of matching company objects
// Used by: impact.html, portfolio.html,
//          company.html, load_news.js
// ─────────────────────────────────────────

function detectCompanies(title, summary) {
    const text = (title + " " + (summary || "")).toLowerCase();
    const found = [];

    masterCompanyDatabase.forEach(function(company) {
        const isMatch = company.keywords.some(function(keyword) {
            return text.includes(keyword);
        });

        if (isMatch && !found.some(function(c) { return c.id === company.id; })) {
            found.push(company);
        }
    });

    return found;
}


// ─────────────────────────────────────────
// detectImpactFromTitle()
// Input: news title + summary (strings)
// Output: { class: 'bullish/bearish/neutral',
//           label: '🟢 Bullish' etc }
//
// ⚠️ SWAP READY FOR CLAUDE API:
// When credits added, replace body with:
// const result = await callClaudeAPI(title, summary);
// return { class: result.impact, label: ... };
// ─────────────────────────────────────────

function detectImpactFromTitle(title, summary) {
    const text = (title + " " + (summary || "")).toLowerCase();

    const bullishWords = [
        "rise", "rises", "rising", "risen",
        "gain", "gains", "gaining",
        "surge", "surges", "surging",
        "boost", "boosts", "boosted",
        "growth", "grow", "growing",
        "profit", "profits", "record",
        "strong", "strength", "positive",
        "beat", "beats", "outperform",
        "rally", "rallies", "bullish",
        "upgrade", "expansion",
        "revenue up", "margin up",
    ];

    const bearishWords = [
        "fall", "falls", "falling", "fallen",
        "drop", "drops", "dropping",
        "decline", "declines", "declining",
        "loss", "losses", "losing",
        "weak", "weakness", "negative",
        "miss", "misses", "underperform",
        "crash", "crashes", "bearish",
        "downgrade", "concern", "risk",
        "warning", "pressure", "slowdown",
        "revenue down", "margin down",
        "contraction",
    ];

    let bullishCount = 0;
    let bearishCount = 0;

    bullishWords.forEach(function(w) { if (text.includes(w)) bullishCount++; });
    bearishWords.forEach(function(w) { if (text.includes(w)) bearishCount++; });

    if (bullishCount > bearishCount) return { class: 'bullish', label: '🟢 Bullish' };
    if (bearishCount > bullishCount) return { class: 'bearish', label: '🔴 Bearish' };
    return { class: 'neutral', label: '🟡 Neutral' };
}


// ─────────────────────────────────────────
// splitIntoPoints()
// Input: raw RSS summary string
// Output: HTML string of <li> items
//
// ⚠️ SWAP READY FOR CLAUDE API:
// When credits added, replace body with
// Claude API call that returns proper
// crisp key points
// ─────────────────────────────────────────

function splitIntoPoints(summary) {
    if (!summary) return '<li>No summary available</li>';

    // Remove HTML tags if any came from RSS
    const clean = summary.replace(/<[^>]*>/g, '').trim();

    // Split by period or semicolon into sentences
    const sentences = clean
        .split(/[.;]/)
        .map(function(s) { return s.trim(); })
        .filter(function(s) { return s.length > 20; });

    // Show max 3 points
    const points = sentences.slice(0, 3);

    if (points.length === 0) {
        return '<li>' + clean.slice(0, 150) + '</li>';
    }

    return points.map(function(p) {
        return '<li>' + p + '</li>';
    }).join('');
}


// ─────────────────────────────────────────
// detectCommodities()
// Input: news title + summary
// Output: array of commodity IDs
// Used for scroll highlight on dashboard
// ─────────────────────────────────────────

function detectCommodities(title, summary) {
    const text = (title + " " + (summary || "")).toLowerCase();
    const found = [];

    const commodityMap = {
        'gold':        'gold',
        'silver':      'silver',
        'crude oil':   'crude-oil',
        'crude':       'crude-oil',
        'brent':       'crude-oil',
        'wti':         'crude-oil',
        'natural gas': 'natural-gas',
        'copper':      'copper',
        'zinc':        'zinc',
        'aluminium':   'aluminium',
        'aluminum':    'aluminium',
        'coal':        'coal',
        'platinum':    'platinum',
        'lithium':     'lithium',
    };

    for (var keyword in commodityMap) {
        if (text.includes(keyword) && !found.includes(commodityMap[keyword])) {
            found.push(commodityMap[keyword]);
        }
    }

    return found;
}


// ─────────────────────────────────────────
// categorizeNews()
// Input: news title + summary
// Output: 'geopolitical' / 'commodity' / 'sector'
// ─────────────────────────────────────────

const geopoliticalKeywords = [
    "war", "conflict", "sanction", "tariff", "trade war",
    "russia", "ukraine", "china", "taiwan", "iran", "israel",
    "middle east", "nato", "g20", "g7", "brics",
    "geopolitical", "diplomatic", "military", "attack",
    "election", "government policy",
    "supply chain", "embargo", "ban", "restriction",
    "north korea", "south korea", "saudi arabia",
    "coup", "protest", "nuclear", "semiconductor",
];

const commodityKeywords = [
    "gold", "silver", "copper", "zinc", "aluminium",
    "crude oil", "crude", "brent", "wti", "natural gas",
    "oil price", "commodity", "commodities",
    "metal", "metals", "coal", "platinum", "palladium",
    "lithium", "cobalt", "rare earth",
    "wheat", "corn", "rice", "soybean", "sugar",
    "cotton", "coffee", "palm oil", "fertilizer",
    "opec", "oil supply", "oil demand", "refinery",
    "mining", "ore", "bullion",
];

const sectorKeywords = [
    "nifty", "sensex", "stock market", "share market",
    "rbi", "repo rate", "interest rate", "banking sector",
    "npa", "loan growth", "credit growth",
    "it sector", "software exports", "tech company",
    "pharma", "pharmaceutical", "drug",
    "steel", "aluminium sector", "metal sector",
    "fmcg", "consumer goods", "retail",
    "telecom", "mobile", "broadband",
    "real estate", "realty", "property",
    "auto sector", "automobile", "vehicle sales",
    "ipo", "quarterly results", "earnings",
];

function categorizeNews(title, summary) {
    const text = (title + " " + (summary || "")).toLowerCase();

    // Company mention = sector news (most specific)
    const companiesFound = detectCompanies(title, summary);
    if (companiesFound.length > 0) return 'sector';

    // Commodity keywords
    for (var i = 0; i < commodityKeywords.length; i++) {
        if (text.includes(commodityKeywords[i])) return 'commodity';
    }

    // Geopolitical keywords
    for (var j = 0; j < geopoliticalKeywords.length; j++) {
        if (text.includes(geopoliticalKeywords[j])) return 'geopolitical';
    }

    // Sector keywords
    for (var k = 0; k < sectorKeywords.length; k++) {
        if (text.includes(sectorKeywords[k])) return 'sector';
    }

    return 'geopolitical';
}