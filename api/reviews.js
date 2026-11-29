/*
  AZ Driving School - live Google reviews (Vercel serverless function, no npm packages)
  Returns your Google rating, review count and up to 5 reviews as JSON for the website to display.

  ONE-TIME SETUP (Vercel > Project > Settings > Environment Variables, then redeploy):
    GOOGLE_PLACES_KEY = your Google API key (Places API (New) enabled, restricted to that API)
    GOOGLE_PLACE_ID   = your Place ID (starts with ChIJ)
  The key stays on the server and is never sent to visitors' browsers.
  Google is asked at most about once a day (the answer is cached), so cost is minimal.
*/
'use strict';
module.exports = async (req, res) => {
  const key = process.env.GOOGLE_PLACES_KEY, id = process.env.GOOGLE_PLACE_ID;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  if (!key || !id) { res.setHeader('Cache-Control', 'no-store'); return res.status(200).end(JSON.stringify({ ok: false, reason: 'not-configured' })); }
  try {
    const r = await fetch('https://places.googleapis.com/v1/places/' + encodeURIComponent(id), {
      headers: { 'X-Goog-Api-Key': key, 'X-Goog-FieldMask': 'rating,userRatingCount,googleMapsUri,reviews' }
    });
    if (!r.ok) throw new Error('google ' + r.status);
    const d = await r.json();
    const reviews = (d.reviews || []).filter(v => v && v.rating >= 4 && v.text && v.text.text).slice(0, 5).map(v => ({
      name: (v.authorAttribution && v.authorAttribution.displayName) || 'Google user',
      rating: v.rating, text: String(v.text.text).slice(0, 420), when: v.relativePublishTimeDescription || ''
    }));
    // cache at Vercel's edge for a day; serve a stale copy for up to a week while refreshing
    res.setHeader('Cache-Control', 'public, s-maxage=86400, stale-while-revalidate=604800');
    return res.status(200).end(JSON.stringify({ ok: true, rating: d.rating || null, count: d.userRatingCount || 0, url: d.googleMapsUri || '', reviews }));
  } catch (e) {
    res.setHeader('Cache-Control', 'no-store');
    return res.status(200).end(JSON.stringify({ ok: false, reason: 'unavailable' }));
  }
};
