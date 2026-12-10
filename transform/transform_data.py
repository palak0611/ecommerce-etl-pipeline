import pandas as pd

from utils.logger import get_logger

logger = get_logger(__name__)

def transform_carts(raw_carts):
    if not raw_carts:
        raise ValueError("No cart data received")

    carts = pd.DataFrame(raw_carts).drop_duplicates(subset="id")

    # One row for each product in each cart
    items = pd.DataFrame([
        {
            "cart_id": cart["id"],
            "product_id": p.get("id"),
            "title": p.get("title"),
            "unit_price": p.get("price"),
            "quantity": p.get("quantity"),
            "line_total": p.get("total"),
            "discount_percentage": p.get("discountPercentage"),
            "discounted_total": p.get("discountedTotal"),
        }
        for cart in carts.to_dict("records")
        for p in cart["products"]
    ])

    # Keep only rows that pass the checks
    valid = (
        items.notna().all(axis=1)
        & (items["quantity"] > 0)
        & (items["unit_price"] > 0)
        & (items["discounted_total"] <= items["line_total"])
    )
    logger.info("Rejected %d invalid rows", (~valid).sum())

    # Combine a product repeated within the same cart
    items = items[valid].groupby(["cart_id", "product_id"], as_index=False).agg(
        title=("title", "first"),
        unit_price=("unit_price", "first"),
        quantity=("quantity", "sum"),
        line_total=("line_total", "sum"),
        discount_percentage=("discount_percentage", "first"),
        discounted_total=("discounted_total", "sum"),
    )
    items["title"] = items["title"].str.strip()

    products = items[["product_id", "title"]].drop_duplicates(subset="product_id")

    carts = carts.rename(columns={
        "id": "cart_id",
        "userId": "user_id",
        "total": "cart_total",
        "discountedTotal": "discounted_total",
        "totalProducts": "total_products",
        "totalQuantity": "total_quantity",
    })
    carts = carts[carts["cart_id"].isin(items["cart_id"])][[
        "cart_id", "user_id", "cart_total", "discounted_total",
        "total_products", "total_quantity",
    ]]

    return products, carts, items.drop(columns="title")