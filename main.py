from extract.extract_data import extract_carts
from load.load_data import load_data
from transform.transform_data import transform_carts
from utils.logger import get_logger

logger = get_logger("pipeline")

def main():
    try:
        logger.info("Pipeline started")
        raw_carts = extract_carts()
        products, carts, items = transform_carts(raw_carts)
        load_data(products, carts, items)
        logger.info("Pipeline finished successfully")
    except Exception:
        logger.exception("Pipeline failed")
        raise

if __name__ == "__main__":
    main()