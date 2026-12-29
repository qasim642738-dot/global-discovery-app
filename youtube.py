import urllib.request
import urllib.parse
import json

API_KEY = "AIzaSyCyupCggbSHHHg719YvItOZbgcdROqWZUc"

topic = input("For any video search here!? ")
query = urllib.parse.quote(topic)

base_url = "https://www.googleapis.com"
endpoint = "/youtube/v3/search?part=snippet&q="
url = f"{base_url}{endpoint}{query}&type=video&maxResults=5&key={API_KEY}"

try:
    response = urllib.request.urlopen(url)
    data = json.loads(response.read())

    print(f"\n--- '{topic}' ke liye Top 5 Videos ---\n")
    for i, item in enumerate(data["items"], 1):
        title = item["snippet"]["title"]
        channel = item["snippet"]["channelTitle"]
        video_id = item["id"]["videoId"]
        link = "https://youtube.com" + video_id
        
        print(f"{i}. {title}")
        print(f"   Channel: {channel}")
        print(f"   Link: {link}\n")

except Exception as e:
    print("Error aaya:", e)
