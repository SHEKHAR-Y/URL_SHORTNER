from fastapi import APIRouter, Request, status, Depends

from app.schemas.link import Link

router = APIRouter()

@router.post("/reduce", status_code=status.HTTP_201_CREATED)
async def reduce(request: Request, data: Link):
    return {"message": "URL shortened successfully", "original_url": data.url}