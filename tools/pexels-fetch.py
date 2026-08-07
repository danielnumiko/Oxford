#!/usr/bin/env python3
"""
Pexels fallback image fetcher for Sitekit rollouts.

Fetches royalty-free, keyword-matched images from the Pexels API to populate
Sitekit component placeholders when a client supplies no imagery.
See docs/imagery.md for the full flow (including placing images into Figma).

Requires a Pexels API key in the environment (NEVER hardcode / commit it):

    export PEXELS_API_KEY=your_key_here     # free key: https://www.pexels.com/api/

or copy .env.example to .env (gitignored) and set it there.

Usage:
    python tools/pexels-fetch.py "polling station uk" -n 3 -o ./images
    python tools/pexels-fetch.py "university campus" --exclude usa,american --prefer uk,british -o ./images
"""
import os, sys, json, argparse, subprocess, urllib.parse

# Pexels' WAF rejects non-browser user agents — send a realistic one.
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")


def curl(url, headers=None):
    cmd = ["curl", "-sS", "-A", UA, "--max-time", "30"]
    for h in (headers or []):
        cmd += ["-H", h]
    cmd.append(url)
    return subprocess.run(cmd, capture_output=True).stdout


def main():
    ap = argparse.ArgumentParser(
        description="Fetch royalty-free, keyword-matched Pexels images (Sitekit fallback imagery).")
    ap.add_argument("query", help="search terms, e.g. 'university campus students'")
    ap.add_argument("-n", "--count", type=int, default=1, help="how many images to save")
    ap.add_argument("-o", "--out", default=".", help="output directory")
    ap.add_argument("--orientation", default="landscape",
                    choices=["landscape", "portrait", "square"])
    ap.add_argument("--exclude", default="",
                    help="comma-separated terms to reject if in a photo's alt/url (e.g. usa,american)")
    ap.add_argument("--prefer", default="",
                    help="comma-separated terms to rank up (e.g. uk,british,london)")
    args = ap.parse_args()

    key = os.environ.get("PEXELS_API_KEY")
    if not key:
        sys.exit("ERROR: PEXELS_API_KEY not set. See .env.example / docs/imagery.md — "
                 "get a free key at https://www.pexels.com/api/")

    bad = [t.strip().lower() for t in args.exclude.split(",") if t.strip()]
    good = [t.strip().lower() for t in args.prefer.split(",") if t.strip()]
    os.makedirs(args.out, exist_ok=True)

    url = "https://api.pexels.com/v1/search?" + urllib.parse.urlencode(
        {"query": args.query, "per_page": 40, "orientation": args.orientation})
    try:
        data = json.loads(curl(url, [f"Authorization: {key}"]))
    except Exception:
        sys.exit("ERROR: could not parse Pexels response (check the key or rate limit).")
    if isinstance(data, dict) and data.get("error"):
        sys.exit(f"Pexels API error: {data['error']}")

    def text(p):
        return ((p.get("alt") or "") + " " + (p.get("url") or "")).lower()

    cands = [p for p in data.get("photos", []) if not any(b in text(p) for b in bad)]
    if good:
        cands.sort(key=lambda p: sum(1 for g in good if g in text(p)), reverse=True)
    if not cands:
        sys.exit(f"No suitable results for '{args.query}' (of {len(data.get('photos', []))} returned).")

    slug = args.query.lower().replace(" ", "-")[:40]
    manifest = []
    for i, p in enumerate(cands[:args.count]):
        src = p["src"].get("landscape") or p["src"].get("large")
        img = curl(src)
        fn = os.path.join(args.out, f"{slug}-{i + 1}.jpg")
        with open(fn, "wb") as f:
            f.write(img)
        manifest.append({"file": fn, "photographer": p.get("photographer"),
                         "alt": p.get("alt"), "pexels_url": p.get("url")})

    # manifest doubles as an attribution record (Pexels doesn't require it, but keep it)
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
