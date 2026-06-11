from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.database import get_db
from app.models.drawing import Category, Drawing
from app.worker.tasks import trigger_retrain

router = APIRouter()


class FeedbackRequest(BaseModel):
    drawing_id: int
    corrected_label: str
    session_id: str


class FeedbackResponse(BaseModel):
    drawing_id: int
    corrected_label: str
    retrain_triggered: bool


@router.post("", response_model=FeedbackResponse)
async def submit_feedback(body: FeedbackRequest, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Drawing).where(Drawing.id == body.drawing_id))
    drawing = result.scalar_one_or_none()
    if not drawing:
        raise HTTPException(status_code=404, detail="Drawing not found")

    drawing.corrected_label = body.corrected_label

    cat_result = await db.execute(select(Category).where(Category.name == body.corrected_label))
    category = cat_result.scalar_one_or_none()
    if not category:
        category = Category(name=body.corrected_label, sample_count=1)
        db.add(category)
    else:
        category.sample_count += 1

    await db.commit()

    pending = await _count_pending_feedback(db)
    retrain = pending >= settings.ML_RETRAIN_MIN_SAMPLES
    if retrain:
        trigger_retrain.delay()

    return FeedbackResponse(
        drawing_id=body.drawing_id,
        corrected_label=body.corrected_label,
        retrain_triggered=retrain,
    )


async def _count_pending_feedback(db: AsyncSession) -> int:
    result = await db.execute(
        select(Drawing).where(Drawing.corrected_label.isnot(None))
    )
    return len(result.scalars().all())
