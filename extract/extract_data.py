import time
import json
from datetime import datetime
from pathlib import Path

import requests

from utils.logger import get_logger

logger = get_logger(__name__)
API_URL = "https://dummyjson.com/carts"

def fetch_page(params, attempts=3):
    for attempt in range(1, attempts + 1):
        try:
            response = requests.get(API_URL, params=params, timeout=60)
            response.raise_for_status()
            return response.json()
        except (requests.ConnectionError, requests.Timeout) as error:
            logger.warning("Attempt %d failed: %s", attempt, error)
            if attempt == attempts:
                raise
            time.sleep(5)

def extract_carts(page_size=20):
    carts, skip = [], 0

    while True:
        data = fetch_page({"limit": page_size, "skip": skip})
        carts.extend(data["carts"])
        skip += len(data["carts"])

        if not data["carts"] or skip >= data["total"]:
            break

    raw_dir = Path("data/raw")
    raw_dir.mkdir(parents=True, exist_ok=True)
    raw_file = raw_dir / f"carts_{datetime.now():%Y%m%d_%H%M%S}.json"
    raw_file.write_text(json.dumps(carts, indent=2), encoding="utf-8")

    logger.info("Extracted %d carts into %s", len(carts), raw_file)
    return carts

if __name__ == "__main__":
    extract_carts()