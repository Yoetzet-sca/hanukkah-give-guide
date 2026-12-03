"""Reads the campaign total from Give Lively's public live-donations page and writes totals.json.
Run by .github/workflows/totals.yml every 10 minutes. Leaves totals.json alone if it cannot read a believable total."""
import json, re, sys, datetime, pathlib
from playwright.sync_api import sync_playwright

URL = "https://secure.givelively.org/donations/sephardic-community-alliance/the-hanukkah-give-guide"
OUT = pathlib.Path(__file__).resolve().parent.parent / "totals.json"

def read_page():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36 hanukkahgiveguide-totals")
        resp = pg.goto(URL, wait_until="networkidle", timeout=60000)
        html = pg.content()
        print(f"HTTP {resp.status if resp else '?'}, title: {pg.title()!r}, bot check: {'captcha-delivery' in html}, html length: {len(html)}")
        last, stable = None, 0
        for _ in range(30):                      # the number counts up on load: wait until it stops changing
            pg.wait_for_timeout(1000)
            text = pg.inner_text("body")
            if last == text: stable += 1
            else: stable, last = 0, text
            if stable >= 3: break
        b.close()
        return last or ""

def parse(text):
    flat = re.sub(r"\s+", " ", text)
    m = re.search(r"\$([\d,]+(?:\.\d{1,2})?)\s*(?:raised|\$[\d,]+(?:\.\d{1,2})?\s*goal)", flat, re.I)
    d = re.search(r"raised by ([\d,]+) donors?", flat, re.I)
    if not m: return None, None
    return float(m.group(1).replace(",", "")), (int(d.group(1).replace(",", "")) if d else None)

def main():
    text = read_page()
    raised, donors = parse(text)
    old = {}
    try: old = json.loads(OUT.read_text())
    except Exception: pass
    prev = float(old.get("raised", 0) or 0) if not isinstance(old.get("raised"), dict) else 0
    if raised is None:
        print("Could not find the total on the page; leaving totals.json as is."); print(text[:500]); return
    if raised == 0 and (donors or prev > 0):
        print(f"Page shows $0 (donors={donors}, previous={prev}); probably not loaded. Leaving totals.json as is."); return
    if prev and raised < prev * 0.5:
        print(f"Total dropped from {prev} to {raised}; looks wrong. Leaving totals.json as is."); return
    if raised == prev and old.get("donors") == donors:
        print(f"No change: ${raised:,.0f}"); return
    new = {"updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "raised": round(raised, 2), "donors": donors, "source": URL}
    OUT.write_text(json.dumps(new, indent=1) + "\n")
    print(f"Updated: ${raised:,.2f} from {donors} donors (was ${prev:,.2f})")

if __name__ == "__main__":
    main()
