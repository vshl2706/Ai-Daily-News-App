"""News reader app.  Run: streamlit run app.py"""
import datetime
import json
import pathlib

import feedparser
import streamlit as st

from news_agent import FEEDS, run_agent

BBC = "https://feeds.bbci.co.uk/"
ALL_FEEDS = {**FEEDS,
             "Science": BBC + "news/science_and_environment/rss.xml",
             "Health": BBC + "news/health/rss.xml",
             "Sport": BBC + "sport/rss.xml"}
SAVED = pathlib.Path(__file__).parent / "saved.json"

st.set_page_config(page_title="My Daily News", page_icon="📰", layout="wide")


@st.cache_data(ttl=900)
def load_news():
    news = {}
    for topic, url in ALL_FEEDS.items():
        news[topic] = [{
            "title": e.title, "summary": e.get("summary", ""), "link": e.link,
            "image": (e.get("media_thumbnail") or [{}])[0].get("url"),
        } for e in feedparser.parse(url).entries[:12]]
    return news, datetime.datetime.now().strftime("%d %b, %I:%M %p")


def read_saved():
    try:
        return json.loads(SAVED.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def toggle_save(story):
    saved = read_saved()
    if saved.pop(story["link"], None) is None:
        saved[story["link"]] = story
    SAVED.write_text(json.dumps(saved), encoding="utf-8")


def show_cards(stories, tab):
    if not stories:
        st.info("No stories to show.")
    saved = read_saved()
    for start in range(0, len(stories), 3):
        for col, s in zip(st.columns(3), stories[start:start + 3]):
            with col.container(border=True):
                if s["image"]:
                    st.image(s["image"], use_container_width=True)
                st.subheader(s["title"])
                st.write(s["summary"])
                st.link_button("Read full story", s["link"])
                st.button("★ Saved" if s["link"] in saved else "☆ Save",
                          key=f"{tab}-{s['link']}",
                          on_click=toggle_save, args=(s,))


st.title("📰 My Daily News")
search = st.sidebar.text_input("🔍 Search headlines").lower()
if st.sidebar.button("🔄 Refresh"):
    load_news.clear()

news, updated = load_news()
st.caption(f"Last updated: {updated}")

if st.sidebar.button("✨ AI briefing"):
    with st.spinner("Writing your briefing..."):
        try:
            st.session_state.briefing = run_agent()
        except (Exception, SystemExit) as e:
            st.error(f"Could not create the briefing: {e}")
if "briefing" in st.session_state:
    with st.expander("✨ AI briefing", expanded=True):
        st.markdown(st.session_state.briefing.replace("$", "\\$"))

names = list(news) + ["⭐ Saved"]
for name, tab in zip(names, st.tabs(names)):
    with tab:
        stories = news.get(name, list(read_saved().values()))
        show_cards([s for s in stories
                    if search in (s["title"] + s["summary"]).lower()], name)
