"""
W1 signal S1h: Google News RSS search for Lagos staff awards events.

Fetches the W1 keyword set (output/campaigns/held-staff-awards-last-year/workflow-spec.md,
section 3) from Google News RSS with Nigerian settings (hl=en-NG, gl=NG, ceid=NG:en),
dedupes items by link, and writes them to a JSON file. Runs outside Clay, so it uses
0 Clay actions; the rows are then written to the "Signal Items" table in Clay.

Usage (from the repo root):
    tools/rex/.venv/Scripts/python tools/signals/w1_google_news.py OUT.json

Each query adds " Nigeria" to the spec keyword to keep results local.
"""
import json
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from html import unescape
import re

QUERIES = [
    # (mode, keyword) from the W1 spec, section 3
    ("past", '"long service award"'),
    ("past", '"staff awards"'),
    ("past", '"employee of the year"'),
    ("past", '"end of year party" awards'),
    ("past", '"awards night" staff'),
    ("past", '"excellence award" staff'),
    ("past", '"leadership award" staff'),
    ("upcoming", '"nominations open" staff awards'),
    ("upcoming", 'staff awards "2026"'),
    ("upcoming", '"end of year party" 2026'),
    ("upcoming", '"awards night" January 2027'),
]

RSS = "https://news.google.com/rss/search?q={q}&hl=en-NG&gl=NG&ceid=NG:en"


def strip_html(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", unescape(s or ""))).strip()


def fetch(mode: str, keyword: str) -> list[dict]:
    q = f"{keyword} Nigeria"
    url = RSS.format(q=urllib.parse.quote(q))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (rss reader)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        root = ET.fromstring(r.read())
    items = []
    for it in root.iter("item"):
        src = it.find("source")
        pub = it.findtext("pubDate") or ""
        try:
            pub_iso = parsedate_to_datetime(pub).date().isoformat()
        except Exception:
            pub_iso = ""
        items.append({
            "title": (it.findtext("title") or "").strip(),
            "link": (it.findtext("link") or "").strip(),
            "publisher": (src.text or "").strip() if src is not None else "",
            "published": pub_iso,
            "snippet": strip_html(it.findtext("description") or ""),
            "query": q,
            "query_mode": mode,
        })
    return items


def main(out_path: str) -> None:
    seen, rows = {}, []
    for mode, kw in QUERIES:
        got = fetch(mode, kw)
        print(f"{len(got):4d}  {mode:8s}  {kw}")
        for item in got:
            if item["link"] in seen:
                continue
            seen[item["link"]] = True
            rows.append(item)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
    print(f"{len(rows)} unique items -> {out_path}")


if __name__ == "__main__":
    main(sys.argv[1])
