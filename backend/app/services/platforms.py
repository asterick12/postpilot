PLATFORM_CONFIG = {
    "twitter": {
        "name": "Twitter / X",
        "max_chars": 280,
        "hashtag_count": "2-3",
        "style": "Punchy, concise, hot-take energy. Use line breaks for readability. Can use emojis sparingly. Thread-starter style — make people want to engage.",
        "format": "Single tweet or thread-starter. No fluff.",
    },
    "linkedin": {
        "name": "LinkedIn",
        "max_chars": 3000,
        "hashtag_count": "3-5",
        "style": "Professional but not boring. Open with a hook (first line is everything — it shows before 'see more'). Use short paragraphs. Tell a story or share an insight. End with a question or CTA to drive comments.",
        "format": "Hook → Story/Insight → Takeaway → CTA. Use line breaks generously.",
    },
    "instagram": {
        "name": "Instagram",
        "max_chars": 2200,
        "hashtag_count": "15-20",
        "style": "Casual, visual-first mindset. Caption should complement an image. Use emojis naturally. Be relatable and authentic. End with a CTA like 'save this' or 'share with someone who needs this'.",
        "format": "Hook → Value → CTA. Hashtags go at the bottom separated by dots.",
    },
    "reddit": {
        "name": "Reddit",
        "max_chars": 10000,
        "hashtag_count": "0",
        "style": "No hashtags, no emojis, no marketing speak. Be genuine, add value, sound like a real person sharing something interesting. Redditors hate self-promotion — frame it as sharing knowledge or starting a discussion.",
        "format": "Title-style hook + detailed body. Can use markdown formatting.",
    },
    "threads": {
        "name": "Threads",
        "max_chars": 500,
        "hashtag_count": "2-3",
        "style": "Conversational, Twitter-like but slightly more relaxed. Think of it as talking to a friend about something interesting. Can be longer than a tweet but still concise.",
        "format": "Conversational take with a hook. Slightly longer than Twitter.",
    },
}


def get_platform_prompt(platform: str) -> str:
    config = PLATFORM_CONFIG[platform]
    return f"""
Platform: {config['name']}
Character limit: {config['max_chars']}
Hashtags: {config['hashtag_count']}
Style guide: {config['style']}
Format: {config['format']}
""".strip()
