import logging
from pathlib import Path

from app.core.config import settings
from app.worker import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(name="trigger_retrain", bind=True, max_retries=3)
def trigger_retrain(self):
    """Background task: fine-tune the model on user feedback data."""
    try:
        logger.info("Starting model retraining...")
        checkpoint_dir = Path(settings.ML_MODEL_PATH).parent
        checkpoint_dir.mkdir(parents=True, exist_ok=True)

        # Training pipeline will be implemented in ml/src/training/
        # For now, log the trigger event
        logger.info("Retraining queued — training pipeline not yet connected")
        return {"status": "queued", "checkpoint": str(settings.ML_MODEL_PATH)}

    except Exception as exc:
        logger.error("Retraining failed: %s", exc)
        raise self.retry(exc=exc, countdown=60)
