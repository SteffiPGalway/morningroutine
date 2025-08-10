import feedparser

def get_news_from_rss(rss_url="https://partner-feeds.beta.20min.ch/rss/20minuten"):
    feed = feedparser.parse(rss_url)
    entries = feed.entries
    if not entries:
        print("No news articles found.")
        return "Keine Nachrichten gefunden."

    text = ''
    for entry in entries[:5]:
        title = entry.get('title', 'Kein Titel')
        summary = entry.get('summary', 'Keine Beschreibung')
        text += f"Headline: {title}. Description: {summary}.\n\n"
    return text.strip()
