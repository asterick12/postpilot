# ▲ PostPilot

One topic. Every platform. Ready to post.

![Python](https://img.shields.io/badge/Python-3.11+-3776ab?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?logo=fastapi)
![Claude](https://img.shields.io/badge/Claude-Sonnet_4-orange?logo=anthropic)
![License](https://img.shields.io/badge/License-MIT-green)

## What is PostPilot?

PostPilot is an AI-powered social media content engine. Paste any topic, article URL, or idea — select your target platforms — and get perfectly tailored posts for each one in seconds.

Each platform has different rules: character limits, tone, formatting, hashtag culture. PostPilot handles all of that automatically.

## Supported Platforms

| Platform | Max Chars | Style |
|----------|-----------|-------|
| Twitter/X | 280 | Punchy, hot-take, engagement-driven |
| LinkedIn | 3,000 | Professional storytelling with hooks |
| Instagram | 2,200 | Casual, emoji-friendly, CTA-focused |
| Reddit | 10,000 | Genuine, no-marketing-speak, discussion-style |
| Threads | 500 | Conversational, relaxed Twitter-adjacent |

## Features

- 🎯 Platform-specific optimization with character limits and style guides
- 🔗 URL scraping — paste an article link, it extracts the content
- 💬 Optional context box — add your thoughts, perspective, or instructions for how you want the content presented
- 🎨 6 tone options — informative, professional, casual, humorous, inspirational, controversial
- 📋 One-click copy for each generated post
- 💡 Strategy tips explaining why each post works
- ⚡ FastAPI backend with proper service architecture

## Architecture

```
PostPilot/
├── backend/
│   ├── app/
│   │   ├── main.py            # FastAPI app + CORS config
│   │   ├── routes/
│   │   │   └── generate.py    # POST /api/generate endpoint
│   │   ├── services/
│   │   │   ├── ai.py          # Claude API integration
│   │   │   ├── platforms.py   # Platform configs & prompt builder
│   │   │   └── scraper.py     # URL content extraction (BeautifulSoup)
│   │   └── schemas/
│   │       └── post.py        # Pydantic request/response models
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   └── index.html             # Standalone UI (zero build step)
└── README.md
```

## Getting Started

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Add your Anthropic API key to .env

uvicorn app.main:app --reload
```

API docs at `http://localhost:8000/docs`

### Frontend

```bash
cd frontend
python -m http.server 3000
# Open http://localhost:3000
```

## API Reference

### `POST /api/generate`

```json
{
  "topic": "India's new semiconductor policy",
  "platforms": ["twitter", "linkedin", "instagram"],
  "tone": "informative",
  "context": "Present from a student's perspective, focus on supply chain angle"
}
```

**Response** returns `topic_summary` + array of `posts`, each with `platform`, `content`, `character_count`, `hashtags`, and `tips`.

### `GET /health`

Returns `{"status": "ok"}`.

## Tech Stack

- **Backend**: Python 3.11+, FastAPI, Pydantic v2
- **AI**: Claude Sonnet 4 (Anthropic API)
- **Scraping**: httpx + BeautifulSoup4
- **Frontend**: Vanilla HTML/CSS/JS (zero dependencies, no build step)

## License

MIT © 2026
