"""Helpers for unique browser evidence filenames."""
import re
import uuid
from pathlib import Path


def screenshot_path(directory, test_id, worker_id="master"):
    safe_id = re.sub(r"[^A-Za-z0-9._-]+", "_", test_id).strip("_")
    unique_id = uuid.uuid4().hex[:8]
    return Path(directory) / f"{safe_id}_{worker_id}_{unique_id}.png"
