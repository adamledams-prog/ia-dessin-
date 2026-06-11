"""Training pipeline for fine-tuning the sketch recognition model on user feedback."""

import logging
from pathlib import Path

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, Dataset

logger = logging.getLogger(__name__)


class SketchDataset(Dataset):
    """Dataset loaded from PostgreSQL drawings with corrected labels."""

    def __init__(self, samples: list[tuple[torch.Tensor, int]]):
        self.samples = samples

    def __len__(self) -> int:
        return len(self.samples)

    def __getitem__(self, idx: int) -> tuple[torch.Tensor, int]:
        return self.samples[idx]


def fine_tune(
    model: nn.Module,
    train_data: SketchDataset,
    epochs: int = 5,
    lr: float = 1e-4,
    checkpoint_path: str = "ml/checkpoints/latest.pt",
) -> dict:
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    model.train()

    loader = DataLoader(train_data, batch_size=32, shuffle=True)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    criterion = nn.CrossEntropyLoss()

    total_loss = 0.0
    for epoch in range(epochs):
        epoch_loss = 0.0
        for images, labels in loader:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            epoch_loss += loss.item()

        avg = epoch_loss / max(len(loader), 1)
        total_loss = avg
        logger.info("Epoch %d/%d — loss: %.4f", epoch + 1, epochs, avg)

    Path(checkpoint_path).parent.mkdir(parents=True, exist_ok=True)
    torch.save(model.state_dict(), checkpoint_path)
    logger.info("Model saved to %s", checkpoint_path)

    return {"epochs": epochs, "final_loss": total_loss, "checkpoint": checkpoint_path}
