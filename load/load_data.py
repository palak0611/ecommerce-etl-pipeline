from sqlalchemy import text

from config.database import get_engine
from utils.logger import get_logger

logger = get_logger(__name__)

def upsert(conn, table, df, keys):
    cols = list(df.columns)
    names = ", ".join(cols)
    values = ", ".join(f":{c}" for c in cols)
    updates = ", ".join(f"{c} = new.{c}" for c in cols if c not in keys)

    sql = (
        f"INSERT INTO {table} ({names}) VALUES ({values}) AS new "
        f"ON DUPLICATE KEY UPDATE {updates}"
    )
    conn.execute(text(sql), df.to_dict("records"))
    logger.info("Loaded %d rows into %s", len(df), table)

def load_data(products, carts, items):
    with get_engine().begin() as conn:
        upsert(conn, "products", products, ["product_id"])
        upsert(conn, "carts", carts, ["cart_id"])
        upsert(conn, "cart_items", items, ["cart_id", "product_id"])