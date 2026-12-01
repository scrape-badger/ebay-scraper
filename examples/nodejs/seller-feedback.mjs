// Get seller feedback with the ScrapeBadger eBay Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/seller-feedback.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/endpoint/ebay/get-seller-feedback

const username = 'musicmagpie';
const params = new URLSearchParams({
  domain: 'com',
});

const response = await fetch(`https://scrapebadger.com/v1/ebay/sellers/${encodeURIComponent(username)}/feedback?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
