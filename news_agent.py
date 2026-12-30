"""Daily news agent.

Setup:  pip install google-genai feedparser
Key:    free key from Google AI Studio, set as GEMINI_API_KEY
Run:    python news_agent.py
"""
import datetime
import time

import feedparser
from google import genai
from google.genai import errors, types

TOPICS = ["India", "World", "Technology", "Business"]  # change these
MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]  # second is backup

SYSTEM = """You are a daily news agent. Use search_news for each topic.
Format the briefing in Markdown. Give each topic a ## heading and up to 3
stories, each written exactly like this:

![photo](image)

**Short headline**

One plain sentence on what happened. [Read on BBC](link)

Leave out the photo line if the image is none. Put --- between stories. Put the most important story first and
skip duplicates. Use only what the tool returned; do not add details."""


FEEDS = {
    "India": "https://feeds.bbci.co.uk/news/world/asia/india/rss.xml",
    "World": "https://feeds.bbci.co.uk/news/world/rss.xml",
    "Technology": "https://feeds.bbci.co.uk/news/technology/rss.xml",
    "Business": "https://feeds.bbci.co.uk/news/business/rss.xml",
}


def search_news(topic: str) -> str:
    """Get the latest stories. topic: India, World, Technology or Business."""
    if topic not in FEEDS:
        return f"Unknown topic. Choose from: {', '.join(FEEDS)}"
    items = []
    for e in feedparser.parse(FEEDS[topic]).entries[:8]:
        images = e.get("media_thumbnail") or [{}]
        items.append(f"title: {e.title}\nsummary: {e.get('summary', '')}\n"
                     f"date: {e.get('published', '')}\nlink: {e.link}\n"
                     f"image: {images[0].get('url', 'none')}")
    return "\n\n".join(items) or "No results (or the feed could not be loaded)."


def run_agent():
    client = genai.Client()  # reads GEMINI_API_KEY
    today = datetime.date.today().isoformat()
    # The SDK runs the tool loop: the model calls search_news as needed.
    for model in MODELS:
        for wait in (10, 30, 60):
            try:
                reply = client.models.generate_content(
                    model=model,
                    contents=f"Date: {today}. Topics: {', '.join(TOPICS)}.",
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM, tools=[search_news]),
                )
                return reply.text or "No briefing was produced. Try again."
            except errors.ServerError:
                print(f"{model} is busy. Retrying in {wait} seconds...")
                time.sleep(wait)

    raise SystemExit("All models are busy. Try again later.")


if __name__ == "__main__":
    briefing = run_agent()
    print(briefing)
    name = f"news_{datetime.date.today()}.md"
    with open(name, "w", encoding="utf-8") as f:
        f.write(briefing)
