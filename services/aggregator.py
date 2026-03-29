from services.newsapi import fetch_newsapi
from services.gnews import fetch_gnews

def aggregate_news(topic="technology", country=None, language=None):
    news1 = fetch_newsapi(topic, country, language)
    news2 = fetch_gnews(topic, country, language)

    combined = news1 + news2

    # Remove duplicates
    unique = {item["title"]: item for item in combined}

    # Sort latest
    sorted_news = sorted(
        unique.values(),
        key=lambda x: x["published"],
        reverse=True
    )

    return sorted_news