// Search sold listings with the ScrapeBadger eBay Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/completed.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/endpoint/ebay/completed

const params = new URLSearchParams({
  query: 'iphone 15 pro',
  domain: 'com',
});

const response = await fetch(`https://scrapebadger.com/v1/ebay/completed?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
