from fastapi import APIRouter, Request, status, Depends

from sqlalchemy.ext.asyncio import AsyncSession

from app.dependency.auth import get_current_user
from app.core.database import get_db

from app.services.stats import StatsService
from uuid import UUID
from app.schemas.stats import UserURLStatsResponse, URLStats, URLStatsRequest


router = APIRouter()


@router.get("/v1/admin/url", status_code=status.HTTP_200_OK, response_model=UserURLStatsResponse)
async def get_user_url_stats(req: Request, current_user = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    statsservice = StatsService(db=db)

    result = await statsservice.get_all_url(current_user.id)
    return UserURLStatsResponse(urls=result)

@router.get("/v1/admin/{url_id}", status_code=status.HTTP_200_OK, response_model=URLStats)
async def get_url_stats(req: Request, url_id: UUID, current_user = Depends(get_current_user),db: AsyncSession = Depends(get_db)):
    statsservice = StatsService(db=db)

    result = await statsservice.get_url_stats(user_id=current_user.id,  url_id=url_id)
    return URLStats(
        id=result.id,
        original=result.original,
        click_counter=result.click_counter,
        created_at=result.created_at
        )

