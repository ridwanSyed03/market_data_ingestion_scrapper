import json
from pathlib import Path

class BaseFileClient:
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def read(self):
        with open(self.file_path, "r", encoding="utf-8") as f:
            return json.load(f)
