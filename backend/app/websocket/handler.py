import json
import uuid

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.core.config import settings

ws_router = APIRouter()


@ws_router.websocket("/ws/predict")
async def predict_ws(websocket: WebSocket):
    await websocket.accept()
    model = websocket.app.state.model
    session_id = str(uuid.uuid4())

    try:
        while True:
            data = await websocket.receive_text()
            payload = json.loads(data)

            if payload.get("type") == "stroke":
                image_bytes = payload.get("image")
                if not image_bytes:
                    continue

                prediction = model.predict(image_bytes)

                await websocket.send_json({
                    "type": "prediction",
                    "session_id": session_id,
                    "label": prediction["label"],
                    "confidence": prediction["confidence"],
                    "top_k": prediction.get("top_k", []),
                    "above_threshold": prediction["confidence"] >= settings.ML_CONFIDENCE_THRESHOLD,
                })

            elif payload.get("type") == "clear":
                await websocket.send_json({"type": "cleared", "session_id": session_id})

    except WebSocketDisconnect:
        pass
