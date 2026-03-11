import json
import csv
import logging

logger = logging.getLogger(__name__)

def read_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        logger.info(f"File '{path}' uploaded successfully")
        return data
    except FileNotFoundError:
        logger.error(f"File '{path}' not found")
        raise
    except json.JSONDecodeError as e:
        logger.error(f"JSON format error in '{path}': {e}")
        raise

def generate_csv(users, output_path):
    try:
        fields = ["id", "name", "role"]
        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(users)
        logger.info(f"CSV generated successfully: '{output_path}'")
    except Exception as e:
        logger.error(f"Error generating CSV: {e}")
        raise
