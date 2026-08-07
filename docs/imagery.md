# Imagery — fallback population

When a client supplies no imagery, populate Sitekit component placeholders with
**royalty-free** images, matched — in priority order — to: (1) the **brand**,
(2) the **content/copy** in the design, (3) the **subject sector**. Never bake in
copyrighted third-party *site* images; a client's **own** logo/assets are fine.

## Source: Pexels API

Pexels has the best licence (free, no attribution required, commercial use) plus
a keyword search API. It needs a free key.

1. Get a key: <https://www.pexels.com/api/>
2. **Store it as an environment variable — never commit it, never paste it into a chat:**
   ```bash
   export PEXELS_API_KEY=your_key_here
   ```
   or copy [`.env.example`](../.env.example) → `.env` (which is git-ignored) and set it there.

## Fetching

Use the helper (reads the key from `$PEXELS_API_KEY`):

```bash
python tools/pexels-fetch.py "polling station uk" -n 3 -o ./images
python tools/pexels-fetch.py "university campus" --exclude usa,american --prefer uk,british -o ./images
```

Practical notes:
- The Pexels **API needs a browser User-Agent** or its WAF returns `403` (the
  helper sets one). The *website* blocks scraping — use the API only.
- Keyword matching is loose — steer it with `--exclude` (e.g. `usa,american`)
  and `--prefer` (e.g. `uk,british,london`).
- The printed manifest records photographer + source URL per image (attribution
  isn't required by Pexels, but keep the record).

## Placing images into Figma

`createImageAsync` is **disabled** in the `use_figma` sandbox, and `upload_assets`'
`nodeId` only accepts top-level ids. For placeholders inside component instances:

1. Download the image locally (helper above).
2. `upload_assets` (count = N, **no** nodeId) → returns submit URL(s).
3. POST the bytes (multipart `file=@…`) → the response includes an `imageHash`.
4. In `use_figma`, set the placeholder node's fill and drop the temp frame:
   ```js
   node.fills = [{ type: 'IMAGE', imageHash, scaleMode: 'FILL' }];
   ```
5. Optional: tone images consistently via the image paint `filters`
   (`saturation`, `temperature`, …) for a cohesive look.

## Other sources (fallback to the fallback)

| Source | Licence | Keyword match | Notes |
|---|---|---|---|
| **Pexels** (above) | Free, no attribution | ✓ (API) | Needs a key; site scraping blocked |
| **Unsplash** | Free, no attribution | ✓ | Cleanest, but often policy-blocked — best via the user running the Unsplash Figma plugin |
| **LoremFlickr** | Creative Commons | ✓ | No key, but attribution + a small baked-in watermark |
| **Picsum** | Unsplash licence | ✗ (random) | No key, clean, but not subject-matched |
