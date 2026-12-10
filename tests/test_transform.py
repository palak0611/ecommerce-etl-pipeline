from transform.transform_data import transform_carts

def make_cart(cart_id, quantity):
    return {
        "id": cart_id,
        "userId": 1,
        "total": 20,
        "discountedTotal": 18,
        "totalProducts": 1,
        "totalQuantity": quantity,
        "products": [{
            "id": 5,
            "title": "Ball",
            "price": 10,
            "quantity": quantity,
            "total": 20,
            "discountPercentage": 10,
            "discountedTotal": 18,
        }],
    }

def test_duplicate_carts_are_removed():
    products, carts, items = transform_carts([make_cart(1, 2), make_cart(1, 2)])
    assert len(carts) == 1
    assert len(items) == 1

def test_invalid_quantity_is_rejected():
    products, carts, items = transform_carts([make_cart(1, 2), make_cart(2, 0)])
    assert carts["cart_id"].tolist() == [1]