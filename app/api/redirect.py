from fastapi import APIRouter, status, Request, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.services.link import URL_Service

router = APIRouter()


@router.get("/{url_id}")
async def redirect_to_original(request: Request, url_id: str, db: AsyncSession = Depends(get_db)):
    url_service = URL_Service(db)

    result = await url_service.get_original_url(url_id=url_id)
    return RedirectResponse(result, status_code=status.HTTP_302_FOUND)

    
