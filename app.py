import os
from flask import Flask, render_template, request
from duckduckgo_search import DDGS
import urllib.request
import urllib.parse
import json

app = Flask(__name__)
API_KEY = os.environ.get("YOUTUBE_API_KEY", "AIzaSyCyupCggbSHHHg719YvItOZbgcdROqWZUc")

FAKE_MOVIE_WORDS = [
    "trailer", "teaser", "promo", "sneak peek", "ending explained", 
    "explained in hindi", "explained in urdu", "review", "reaction", 
    "roast", "box office", "collection", "how to watch", "how to download",
    "link in description", "telegram link", "making of", "behind the scenes",
    "interview", "cast", "fact", "breakdown"
]

def is_real_movie_or_drama(title, description, is_entertainment_mode):
    if not is_entertainment_mode:
        return True
    combined_text = f"{title} {description}".lower()
    return not any(word in combined_text for word in FAKE_MOVIE_WORDS)

@app.route("/", methods=["GET", "POST"])
def home():
    yt_videos = []
    web_results = []
    topic = ""
    platform = "all"
    content_type = "all"

    if request.method == "POST":
        topic = request.form.get("topic", "").strip()
        platform = request.form.get("platform", "all")
        content_type = request.form.get("content_type", "all")
        is_entertainment = content_type in ["full movie", "drama"]

        if topic:
            # 1. YouTube Videos
            if platform in ["all", "youtube"]:
                try:
                    if content_type == "full movie":
                        q_yt = f'"{topic}" full movie official -trailer -review -explained'
                        duration_param = "&videoDuration=long"
                    elif content_type == "drama":
                        q_yt = f'"{topic}" full episode official -promo -teaser -review'
                        duration_param = "&videoDuration=long"
                    elif content_type != "all":
                        q_yt = f"{topic} {content_type}"
                        duration_param = ""
                    else:
                        q_yt = topic
                        duration_param = ""

                    query = urllib.parse.quote(q_yt)
                    host = "https://www." + "googleapis.com"
                    path = "/youtube/v3/search"
                    params = f"?part=snippet&q={query}&type=video{duration_param}&safeSearch=strict&maxResults=15&key={API_KEY}"
                    
                    response = urllib.request.urlopen(host + path + params)
                    data = json.loads(response.read())
                    
                    for item in data.get("items", []):
                        title = item["snippet"]["title"]
                        desc = item["snippet"].get("description", "")
                        if is_real_movie_or_drama(title, desc, is_entertainment):
                            vid_id = item["id"]["videoId"]
                            yt_videos.append({
                                "id": vid_id,
                                "title": title,
                                "channel": item["snippet"]["channelTitle"],
                                "thumbnail": item["snippet"]["thumbnails"]["high"]["url"],
                                "link": "https://www." + "https://youtube.com" + vid_id
                            })
                        if len(yt_videos) >= 6:
                            break
                except Exception as e:
                    print("YouTube Error:", e)

            # 2. Multi-Platform & Official Streaming Discovery
            try:
                site_filter = ""
                if platform == "social":
                    site_filter = "(site:reddit.com OR site:facebook.com OR site:instagram.com OR site:tiktok.com OR site:x.com OR site:t.me OR site:dailymotion.com)"
                elif platform == "reddit":
                    site_filter = "site:reddit.com"
                elif platform == "telegram":
                    site_filter = "site:t.me"

                if content_type == "full movie":
                    official_sites = "(site:youtube.com OR site:tubitv.com OR site:plex.tv OR site:dailymotion.com OR site:archive.org OR site:netflix.com OR site:primevideo.com)"
                    search_query = f'"{topic}" full movie {site_filter if site_filter else official_sites} -trailer -review'.strip()
                elif content_type == "drama":
                    search_query = f'"{topic}" full episode official {site_filter} -promo -review'.strip()
                else:
                    type_keyword = "" if content_type == "all" else content_type
                    search_query = f"{topic} {type_keyword} {site_filter}".strip()

                with DDGS() as ddgs:
                    results = ddgs.text(search_query, safesearch="on", max_results=15)
                    for r in results:
                        title = r.get("title", "")
                        snippet = r.get("body", "")
                        if is_real_movie_or_drama(title, snippet, is_entertainment):
                            web_results.append({
                                "title": title,
                                "snippet": snippet,
                                "link": r.get("href")
                            })
                        if len(web_results) >= 8:
                            break
            except Exception as e:
                print("Web Search Error:", e)

    return render_template("index.html", yt_videos=yt_videos, web_results=web_results, topic=topic, platform=platform, content_type=content_type)

if __name__ == "__main__":
    app.run(debug=True)
