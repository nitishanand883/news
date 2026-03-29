from fastapi import FastAPI
from services.aggregator import aggregate_news
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow React app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/news")
def get_news(topic: str = "technology", keyword: str = None, country: str = None, language: str = None):
    articles = aggregate_news(topic, country, language)

    if keyword:
        articles = [
            a for a in articles
            if keyword.lower() in a["title"].lower()
        ]

    return {"articles": articles}