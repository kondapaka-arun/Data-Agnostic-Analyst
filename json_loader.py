# data_agnostic_analyst/data_loader/json_loader.py
import json

class JSONLoader:
    def load(self, filepath):
        """Loads a JSON file into a Python dictionary/list."""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data
        except Exception as e:
            print(f"Error loading JSON {filepath}: {e}")
            return None