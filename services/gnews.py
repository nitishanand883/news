import requests
from utils.config import GNEWS_API_KEY

def fetch_gnews(topic="technology", country=None, language=None):
    url = f"https://gnews.io/api/v4/top-headlines?topic={topic}&token={GNEWS_API_KEY}"

    if country:
        url += f"&country={country}"
    if language:
        url += f"&language={language}"

    response = requests.get(url).json()

    articles = []
    for a in response.get("articles", []):
        articles.append({
            "title": a["title"],
            "source": a["source"]["name"],
            "url": a["url"],
            "published": a["publishedAt"]
        })
    return articles