from fastapi import APIRouter, Request, status, Depends
from fastapi.responses import JSONResponse

from app.schemas.link import Link

from sqlalchemy.ext.asyncio import AsyncSession
from app.dependency.auth import get_current_user
from app.core.database import get_db
from app.services.link import URL_Service
from app.schemas.link import LinkResponse

router = APIRouter()

@router.post("/v1/url-shortener", status_code=status.HTTP_201_CREATED, response_model=LinkResponse)
async def reduce(request: Request, data: Link, current_user = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    url_service = URL_Service(db)
    result = await url_service.shorten_url_service(original_url=str(data.url), current_user=current_user)
    if result is None:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"error": "something went wrong even i dont know"}
        )

    return LinkResponse(
        id=result.id,
        original=result.original,
        shortened_url=f"{request.base_url}api/{result.id}"
)

