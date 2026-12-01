"""Vercel entry point for the live demo. Runs in demo mode (no keys) with data in /tmp."""
import os

os.environ.setdefault("AKELA_DATA_DIR", "/tmp/akela-data")

from app import db  # noqa: E402
from app.main import app  # noqa: E402,F401

db.init()
