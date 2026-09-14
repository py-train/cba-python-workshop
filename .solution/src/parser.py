"""Data ingestion and parsing utilities."""

import json
import csv
import logging
from pathlib import Path
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

SUPPORTED_FORMATS = {".json", ".csv"}


def read_json_file(file_path: Path) -> List[Dict[str, Any]]:
    try:
        with open(file_path) as f:
            data = json.load(f)
        logger.info("Loaded %d records from %s", len(data), file_path)
        return data
    except FileNotFoundError:
        logger.error("File not found: %s", file_path)
        raise
    except json.JSONDecodeError as e:
        logger.error("Invalid JSON in %s: %s", file_path, e)
        raise


def read_csv_file(file_path: Path) -> List[Dict[str, Any]]:
    try:
        with open(file_path, newline="") as f:
            records = list(csv.DictReader(f))
        logger.info("Loaded %d records from %s", len(records), file_path)
        return records
    except FileNotFoundError:
        logger.error("File not found: %s", file_path)
        raise


def load_incidents(file_path: Path) -> List[Dict[str, Any]]:
    if file_path.suffix not in SUPPORTED_FORMATS:
        raise ValueError(
            f"Unsupported file format: {file_path.suffix!r}. Supported: {SUPPORTED_FORMATS}"
        )
    if file_path.suffix == ".json":
        return read_json_file(file_path)
    return read_csv_file(file_path)
