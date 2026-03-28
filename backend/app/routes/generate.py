from fastapi import APIRouter, HTTPException
from app.schemas.post import GenerateRequest, GenerateResponse
from app.services.ai import generate_posts
from app.services.scraper import is_url, extract_article_content

router = APIRouter()


@router.post("/generate", response_model=GenerateResponse)
async def generate(request: GenerateRequest):
    """Generate social media posts for selected platforms."""
    try:
        topic = request.topic
        if is_url(topic):
            try:
                topic = await extract_article_content(topic)
            except ValueError as e:
                raise HTTPException(status_code=400, detail=str(e))

        result = await generate_posts(
            topic=topic,
            platforms=[p.value for p in request.platforms],
            tone=request.tone.value,
            context=request.context,
        )

        return GenerateResponse(**result)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")
