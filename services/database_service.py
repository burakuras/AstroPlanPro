import json
import os
import glob
from typing import List
from models.star import Star
from config.settings import DEFAULT_DB_DIR

class DatabaseService:
    def __init__(self, directory: str = DEFAULT_DB_DIR):
        self.directory = directory
        self.current_project_file = None

    def get_project_files(self) -> List[str]:
        files = glob.glob(os.path.join(self.directory, "*.json"))
        return [os.path.basename(f) for f in files]

    def create_project(self, filename: str) -> str:
        if not filename.endswith('.json'):
            filename += '.json'
        filepath = os.path.join(self.directory, filename)
        if not os.path.exists(filepath):
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump([], f)
        return filename

    def load_stars(self, filename: str) -> List[Star]:
        self.current_project_file = os.path.join(self.directory, filename)
        if not os.path.exists(self.current_project_file):
            return []
        try:
            with open(self.current_project_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [Star.from_dict(item) for item in data]
        except Exception as e:
            print(f"Database Read Error: {e}")
            return []

    def save_stars(self, stars: List[Star]) -> None:
        if not self.current_project_file:
            raise ValueError("No project file selected.")
        try:
            data = [star.to_dict() for star in stars]
            with open(self.current_project_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            raise RuntimeError(f"Save error: {str(e)}")