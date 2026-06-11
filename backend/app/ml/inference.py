"""Real-time inference engine for sketch prediction."""

import base64
import io
from pathlib import Path

import numpy as np
import torch
from PIL import Image

from app.core.config import settings
from app.ml.model import SketchCNN

DEFAULT_LABELS = [
    "chat", "chien", "maison", "arbre", "voiture", "soleil", "fleur",
    "poisson", "oiseau", "avion", "bateau", "pomme", "banane", "cœur",
    "étoile", "visage", "main", "livre", "téléphone", "vélo",
]


class ModelInference:
    def __init__(self, model_path: str | None = None):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.labels = DEFAULT_LABELS
        self.model = SketchCNN(num_classes=len(self.labels))
        self.model.to(self.device)
        self.model.eval()

        path = Path(model_path or settings.ML_MODEL_PATH)
        if path.exists():
            self.model.load_state_dict(torch.load(path, map_location=self.device, weights_only=True))

    def predict(self, image_data: str) -> dict:
        tensor = self._preprocess(image_data)

        with torch.no_grad():
            logits = self.model(tensor)
            probs = torch.softmax(logits, dim=1)[0]

        top_k = min(5, len(self.labels))
        values, indices = torch.topk(probs, top_k)

        top_predictions = [
            {"label": self.labels[i], "confidence": round(v.item(), 4)}
            for v, i in zip(values, indices)
        ]

        best = top_predictions[0]
        return {
            "label": best["label"],
            "confidence": best["confidence"],
            "top_k": top_predictions,
        }

    def _preprocess(self, image_data: str) -> torch.Tensor:
        if "," in image_data:
            image_data = image_data.split(",", 1)[1]

        raw = base64.b64decode(image_data)
        img = Image.open(io.BytesIO(raw)).convert("L")
        img = img.resize((settings.ML_CANVAS_SIZE, settings.ML_CANVAS_SIZE), Image.LANCZOS)

        arr = np.array(img, dtype=np.float32) / 255.0
        arr = 1.0 - arr  # invert: white bg → black strokes
        tensor = torch.from_numpy(arr).unsqueeze(0).unsqueeze(0)
        return tensor.to(self.device)
