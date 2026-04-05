// ═══════════════════════════════════════════════════════
// MARKETSENSE — LOAD_NEWS.JS
// ═══════════════════════════════════════════════════════

function buildFetchedCard(item) {
    const commodityIds = detectCommodities(item.title, item.summary);
    const impact = detectImpactFromTitle(item.title, item.summary);

    const commoditiesLink = commodityIds.length > 0
        ? '<a href="#" onclick="scrollToCommodities([\'' + commodityIds.join("','") + '\']); return false;">🛢️ Affected Commodities →</a>'
        : '';

    const sourceLink = item.link
        ? '<a href="' + item.link + '" target="_blank">🔗 ' + item.source + '</a>'
        : '';

    return '<div class="news-card">' +
        '<h3>' + item.title + '</h3>' +
        '<div class="news-meta">' +
            '<span>📰 ' + item.source + '</span>' +
            '<span>📅 ' + item.fetched_at + '</span>' +
            '<span style="color:#4a9eff;">🤖 Auto Fetched</span>' +
        '</div>' +
        '<div class="key-points-title">🔑 Key Points</div>' +
        '<ul>' + splitIntoPoints(item.summary) + '</ul>' +
        '<span class="tag ' + impact.class + '">' + impact.label + '</span>' +
        '<div class="card-links">' +
            '<a href="impact.html?id=' + item.id + '">📊 View Impact →</a>' +
            commoditiesLink +
            sourceLink +
        '</div>' +
    '</div>';
}

async function loadFetchedNews() {
    try {
        let response;
        let usingProcessed = false;

       try {
    response = await fetch('./processed_news.json');
    if (!response.ok) throw new Error('not found');
    const testData = await response.json();
    if (!testData || testData.length === 0) throw new Error('empty');
    usingProcessed = true;
    response = { json: () => Promise.resolve(testData) };
} catch(e) {
    response = await fetch('./news_data.json');
}

        const newsData = await response.json();

        console.log('📰 Articles loaded:', newsData.length);
        console.log(usingProcessed ? '✅ AI news' : '⚠️ Raw news');

        if (!newsData || newsData.length === 0) {
            console.log('❌ Empty news data');
            return;
        }

        const geoContainer    = document.getElementById('geopolitical-container');
        const commContainer   = document.getElementById('commodities-container');
        const sectorContainer = document.getElementById('sector-container');

        if (!geoContainer || !commContainer || !sectorContainer) {
            console.log('❌ Missing containers');
            return;
        }

        let geoCount      = 0;
        let commodityCount = 0;
        let sectorCount   = 0;

        newsData.slice(0, 60).forEach(function(item) {
            var category = item.category || categorizeNews(item.title, item.summary);
            var card = buildFetchedCard(item);

            if (category === 'geopolitical' && geoCount < 20) {
                geoContainer.insertAdjacentHTML('beforeend', card);
                geoCount++;
            } else if (category === 'commodity' && commodityCount < 20) {
                commContainer.insertAdjacentHTML('beforeend', card);
                commodityCount++;
            } else if (category === 'sector' && sectorCount < 20) {
                var emptyMsg = sectorContainer.querySelector('p');
                if (emptyMsg) emptyMsg.remove();
                sectorContainer.insertAdjacentHTML('beforeend', card);
                sectorCount++;
            }
        });

        console.log('✅ Geo=' + geoCount + ' Commodity=' + commodityCount + ' Sector=' + sectorCount);

    } catch(error) {
        console.log('❌ Error:', error.message);
    }
}