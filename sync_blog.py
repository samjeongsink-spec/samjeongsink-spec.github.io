import html
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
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
if any("content" in post and "summary" not in post for post in old):
    old = []
known = {post.get("url") for post in old}
last_date = None
for post in old:
    try:
        date = parsedate_to_datetime(post.get("published", ""))
        last_date = max(last_date, date) if last_date else date
    except (TypeError, ValueError):
        pass
new_items = []
for item in items:
    url = (item.findtext("link") or "").split("?")[0]
    try:
        date = parsedate_to_datetime(item.findtext("pubDate") or "")
    except (TypeError, ValueError):
        date = None
    if url and url not in known and (last_date is None or (date and date > last_date)):
        new_items.append(item)
if not old:
    new_items = new_items[:1]

for item in reversed(new_items):
    title = html.unescape(item.findtext("title") or "").strip()
    url = (item.findtext("link") or "").split("?")[0]
    published = item.findtext("pubDate") or ""
    if not url:
        continue
    log_no = url.rstrip("/").split("/")[-1]
    post_url = f"https://blog.naver.com/PostView.naver?blogId=joick5&logNo={log_no}"
    page_soup = BeautifulSoup(get(post_url), "html.parser")
    article = page_soup.select_one(".se-main-container")
    if article is None:
        continue
    image_urls = []
    for img in article.select("img"):
        src = img.get("data-lazy-src") or img.get("src") or ""
        parent_link = img.find_parent("a")
        link_classes = parent_link.get("class", []) if parent_link else []
        is_social_button = "se-module-image-link-use" in link_classes or bool(re.search(r"/(?:btn|icon|logo|sns)[_-]", src, re.I))
        is_photo = bool(re.search(r"\.(?:jpe?g|webp)(?:[?#]|$)", src, re.I))
        if src.startswith("https://") and is_photo and not is_social_button and src not in image_urls:
            image_urls.append(src)
    desc = BeautifulSoup(item.findtext("description") or "", "html.parser").get_text(" ", strip=True)
    desc = re.sub(r"\s+", " ", desc).strip()
    sentences = [part.strip() for part in re.split(r"(?<=[.!?。])\s+", desc) if part.strip()]
    summary = ""
    for sentence in sentences:
        if summary and len(summary) + len(sentence) + 1 > 250:
            break
        summary = (summary + " " + sentence).strip()
    if not summary:
        summary = desc[:247].rsplit(" ", 1)[0].rstrip(" ,;:") + ("…" if len(desc) > 247 else "")
    if len(image_urls) >= 2:
        before_image, after_image = image_urls[-2], image_urls[-1]
    elif image_urls:
        before_image = after_image = image_urls[0]
    else:
        before_image = after_image = ""
    old.append({"title": title, "url": url, "published": published, "summary": summary,
                "beforeImage": before_image, "afterImage": after_image})
