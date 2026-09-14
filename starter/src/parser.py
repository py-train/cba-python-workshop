"""Data ingestion and parsing utilities.

This module handles reading incident data from various file formats.
"""

import json
import csv
import logging
from pathlib import Path
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


def read_json_file(file_path: Path) -> List[Dict[str, Any]]:
    """Read incidents from a JSON file.

    Args:
        file_path: Path to the JSON file

    Returns:
        List of incident dictionaries

    Raises:
        FileNotFoundError: If file doesn't exist
        json.JSONDecodeError: If file contains invalid JSON

    Error handling pattern (add in Module 3):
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
    """
    # TODO: Implement in Module 1
    # Hint: Use json.load() inside a with-open block
    pass


def read_csv_file(file_path: Path) -> List[Dict[str, Any]]:
    """Read incidents from a CSV file.

    Args:
        file_path: Path to the CSV file

    Returns:
        List of incident dictionaries

    Raises:
        FileNotFoundError: If file doesn't exist
    """
    # TODO: Implement in Module 1
    # Hint: Use csv.DictReader() — follow the same pattern as read_json_file
    # Follow the error handling pattern shown above (Module 3)
    pass


def load_incidents(file_path: Path) -> List[Dict[str, Any]]:
    """Load incidents from a file, auto-detecting format by extension.

    Args:
        file_path: Path to the file (JSON or CSV)

    Returns:
        List of incident dictionaries
    """
    # TODO: Implement in Module 1
    # Hint: Check file_path.suffix and dispatch to the right function
    pass
