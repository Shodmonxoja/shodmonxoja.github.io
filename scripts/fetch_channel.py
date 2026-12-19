import json
import re
from pathlib import Path
import requests
from bs4 import BeautifulSoup

CHANNEL = "xoja_studio"
TAG = "#news"
URL = f"https://t.me/s/{CHANNEL}"

resp = requests.get(URL, timeout=20)
resp.raise_for_status()

soup = BeautifulSoup(resp.text, "html.parser")
posts = []

for wrap in soup.select(".tgme_widget_message_wrap"):
  msg = wrap.select_one(".tgme_widget_message")
  if not msg or not msg.get("data-post"):
    continue

  post_id = msg["data-post"]  # e.g. "your_channel_username/142"
  text_el = msg.select_one(".tgme_widget_message_text")
  time_el = msg.select_one("time")
  photo_el = msg.select_one(".tgme_widget_message_photo_wrap")

  text = text_el.get_text("\n", strip=True) if text_el else ""
  if not re.search(rf"(?<!\w){re.escape(TAG)}(?!\w)", text, flags=re.IGNORECASE):
    continue

  image_url = None
  if photo_el and photo_el.get("style"):
    style = photo_el.get("style")
    match = re.search(r"url\('([^']+)'\)", style) if isinstance(style, str) else None
    if match:
      image_url = match.group(1)

  posts.append({
    "id": post_id,
    "url": f"https://t.me/{post_id}",
    "date": time_el["datetime"] if time_el and time_el.has_attr("datetime") else "",
    "text": text,
    "image": image_url,
  })

posts.reverse()

out_path = Path("data/news.json")
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(json.dumps(posts, ensure_ascii=False, indent=2), encoding="utf-8")
