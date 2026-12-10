USE ecommerce_db;

CREATE TABLE IF NOT EXISTS products (
    product_id INT PRIMARY KEY,
    title VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS carts (
    cart_id INT PRIMARY KEY,
    user_id INT NOT NULL,
    cart_total DECIMAL(12,2),
    discounted_total DECIMAL(12,2),
    total_products INT,
    total_quantity INT
);

CREATE TABLE IF NOT EXISTS cart_items (
    cart_id INT,
    product_id INT,
    unit_price DECIMAL(10,2) NOT NULL,
    quantity INT NOT NULL,
    line_total DECIMAL(12,2),
    discount_percentage DECIMAL(5,2),
    discounted_total DECIMAL(12,2),
    PRIMARY KEY (cart_id, product_id),
    FOREIGN KEY (cart_id) REFERENCES carts(cart_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);