#!/usr/bin/env python3
"""Tells Bing and other IndexNow search engines that the Daykit pages changed.

Run after the GitHub Pages deploy has finished:  python3 _daykit_src/indexnow.py
The key file 6c1049a3c65aeaf54455ae6fbcabf586.txt in the repository root proves that we own the site.
IndexNow accepts only URLs under the folder of the key file (/widgets-public/).
"""
import json
import urllib.request

KEY = "6c1049a3c65aeaf54455ae6fbcabf586"
BASE = "https://apgesto.github.io/widgets-public"
URLS = [
    f"{BASE}/daykit/",
    f"{BASE}/daykit/es/",
    f"{BASE}/daykit/ru/",
    f"{BASE}/daykit/privacy-policy/",
    f"{BASE}/daykit/third-party-notices/",
    f"{BASE}/",
]

body = json.dumps({
    "host": "apgesto.github.io",
    "key": KEY,
    "keyLocation": f"{BASE}/{KEY}.txt",
    "urlList": URLS,
}).encode()
req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=body,
    headers={"Content-Type": "application/json; charset=utf-8"},
)
with urllib.request.urlopen(req, timeout=30) as resp:
    print(resp.status, "OK: 200 or 202 means accepted")
