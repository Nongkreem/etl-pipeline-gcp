CREATE TABLE IF NOT EXISTS ecommerce_orders_cleaned (
    order_id INT,
    customer TEXT,
    order_date DATE,
    product TEXT,
    quantity INT,
    price NUMERIC,
    total_cost NUMERIC
);