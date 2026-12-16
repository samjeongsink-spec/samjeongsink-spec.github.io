import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from bs4 import BeautifulSoup

FEED_URL = "https://rss.blog.naver.com/joick5.xml"
OUT = Path("data/blog-posts.json")
UA = "Mozilla/5.0 (compatible; SamjeongBlogSync/1.0)"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as response:
                return response.read().decode("utf-8", "replace")

                root = ET.fromstring(get(FEED_URL))
                channel = root.find("channel")
                items = channel.findall("item") if channel is not None else []
                OUT.parent.mkdir(parents=True, exist_ok=True)
                old = json.loads(OUT.read_text("utf-8")) if OUT.exists() else []
                known = {p.get("url") for p in old}
                new_items = [i for i in items if (i.findtext("link") or "").split("?")[0] not in known]
                if not old:
                    new_items = new_items[:1]

                    for item in reversed(new_items):
                        title = html.unescape(item.findtext("title") or "").strip()
                            url = (item.findtext("link") or "").split("?")[0]
                                published = item.findtext("pubDate") or ""
                                    if not url:
                                            continue
                                                source = get(url)
                                                    soup = BeautifulSoup(source, "html.parser")
                                                        article = soup.select_one(".se-main-container")
                                                            if article is None:
                                                                    continue
                                                                        for node in article.select("script, style, iframe, video, audio, form"):
                                                                                node.decompose()
                                                                                    for img in article.select("img"):
                                                                                            src = img.get("data-lazy-src") or img.get("src") or ""
                                                                                                    if not src.startswith("https://"):
                                                                                                                img.decompose()
                                                                                                                            continue
                                                                                                                                    img.attrs = {"src": src, "alt": img.get("alt", ""), "loading": "lazy"}
                                                                                                                                        for node in article.find_all(True):
                                                                                                                                                keep = {}
                                                                                                                                                        if node.name == "a" and node.get("href", "").startswith("http"):
                                                                                                                                                                    keep["href"] = node["href"]
                                                                                                                                                                                keep["target"] = "_blank"
                                                                                                                                                                                            keep["rel"] = "noopener noreferrer"
                                                                                                                                                                                                    if node.name not in ("div", "p", "span", "h1", "h2", "h3", "ul", "ol", "li", "figure", "figcaption", "br", "strong", "b", "em", "i", "a", "img"):
                                                                                                                                                                                                                node.unwrap()
                                                                                                                                                                                                                        else:
                                                                                                                                                                                                                                    node.attrs = keep if node.name != "img" else {"src": node.get("src"), "alt": node.get("alt", ""), "loading": "lazy"}
                                                                                                                                                                                                                                        old.append({"title": title, "url": url, "published": published, "content": article.decode_contents()})

                                                                                                                                                                                                                                        if new_items:
                                                                                                                                                                                                                                            OUT.write_text(json.dumps(old, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                                                                                                                                                                                                                                            