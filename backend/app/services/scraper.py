import httpx
from bs4 import BeautifulSoup


async def extract_article_content(url: str) -> str:
    """Fetch a URL and extract the main text content."""
    try:
        async with httpx.AsyncClient(follow_redirects=True, timeout=10.0) as client:
            response = await client.get(url, headers={
                "User-Agent": "Mozilla/5.0 (compatible; PostPilot/1.0)"
            })
            response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()

        article = soup.find("article")
        if article:
            text = article.get_text(separator="\n", strip=True)
        else:
            paragraphs = soup.find_all("p")
            text = "\n".join(p.get_text(strip=True) for p in paragraphs)

        title = ""
        title_tag = soup.find("title")
        if title_tag:
            title = title_tag.get_text(strip=True)

        content = f"Title: {title}\n\n{text}"
        if len(content) > 4000:
            content = content[:4000] + "..."

        return content

    except Exception as e:
        raise ValueError(f"Could not fetch URL: {str(e)}")


def is_url(text: str) -> bool:
    """Check if the input looks like a URL."""
    return text.strip().startswith(("http://", "https://", "www."))
