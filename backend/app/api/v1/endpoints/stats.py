from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.drawing import Category, Drawing

router = APIRouter()


@router.get("")
async def get_stats(db: AsyncSession = Depends(get_db)):
    total_drawings = await db.scalar(select(func.count()).select_from(Drawing))
    total_categories = await db.scalar(select(func.count()).select_from(Category))
    corrected = await db.scalar(
        select(func.count()).select_from(Drawing).where(Drawing.corrected_label.isnot(None))
    )

    return {
        "total_drawings": total_drawings or 0,
        "total_categories": total_categories or 0,
        "corrected_drawings": corrected or 0,
        "learning_progress": round((corrected or 0) / max(total_drawings or 1, 1) * 100, 1),
    }
