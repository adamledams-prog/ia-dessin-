"""Data loading utilities for the ML pipeline."""

from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
CHECKPOINTS_DIR = Path(__file__).resolve().parents[2] / "checkpoints"


def ensure_dirs():
    for d in (RAW_DIR, PROCESSED_DIR, CHECKPOINTS_DIR):
        d.mkdir(parents=True, exist_ok=True)
