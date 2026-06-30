USE inventory_db;

INSERT INTO categories (name) VALUES ('Electronics'), ('Groceries'), ('Stationery');

INSERT INTO suppliers (name, phone, email) VALUES
('Tech Distributors Pvt Ltd', '9876543210', 'contact@techdist.com'),
('FreshMart Suppliers', '9123456780', 'sales@freshmart.com');

INSERT INTO products (sku, name, category_id, supplier_id, price, quantity, reorder_level) VALUES
('ELEC-001', 'Wireless Mouse', 1, 1, 499.00, 50, 10),
('ELEC-002', 'USB-C Cable', 1, 1, 199.00, 100, 20),
('GROC-001', 'Basmati Rice 5kg', 2, 2, 650.00, 30, 5),
('STAT-001', 'Notebook A5', 3, 2, 60.00, 200, 30);

INSERT INTO sales (product_id, quantity_sold, total_price) VALUES
(1, 2, 998.00),
(3, 1, 650.00);
