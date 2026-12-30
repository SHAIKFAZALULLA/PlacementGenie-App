import sys
from pathlib import Path

backend_directory = Path(__file__).resolve().parent
sys.path.insert(0, str(backend_directory))

from app.main import app  # noqa: E402

__all__ = ["app"]
