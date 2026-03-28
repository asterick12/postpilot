import os
import json
import anthropic
from dotenv import load_dotenv
from app.services.platforms import get_platform_prompt

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


async def generate_posts(topic: str, platforms: list[str], tone: str, context: str | None = None) -> dict:
    """Generate social media posts for multiple platforms using Claude."""

    platform_instructions = "\n\n".join(
        [f"--- PLATFORM {i+1} ---\n{get_platform_prompt(p)}" for i, p in enumerate(platforms)]
    )

    context_block = ""
    if context:
        context_block = f"\nUSER'S THOUGHTS & INSTRUCTIONS:\n{context}\n(Incorporate the above perspective and instructions into each post)\n"

    prompt = f"""You are PostPilot, an expert social media content strategist. Generate optimized posts for each platform below.

TOPIC/CONTENT:
{topic}
{context_block}
TONE: {tone}

PLATFORMS TO GENERATE FOR:
{platform_instructions}

RULES:
- Each post MUST respect the platform's character limit
- Each post MUST match the platform's style guide exactly
- Hashtags should be relevant and trending-friendly
- Posts should feel native to each platform, not copy-pasted
- Include a "tips" for each post — a one-liner about why you made that choice
- Keep posts concise — don't pad unnecessarily

Respond ONLY with a JSON object (no markdown, no backticks). Format:
{{
  "topic_summary": "one-line summary of the topic",
  "posts": [
    {{
      "platform": "platform_name",
      "content": "the actual post content including hashtags if applicable",
      "character_count": 123,
      "hashtags": ["tag1", "tag2"],
      "tips": "why this approach works for this platform"
    }}
  ]
}}"""

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        messages=[{"role": "user", "content": prompt}],
    )

    raw_text = "".join(
        block.text for block in message.content if block.type == "text"
    )
    clean = raw_text.replace("```json", "").replace("```", "").strip()

    return json.loads(clean)
