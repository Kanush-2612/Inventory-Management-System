# Smart Inventory Management System

A console-based inventory management system built with **Python** and **MySQL**, designed as a portfolio project demonstrating database design, clean code structure, and core software engineering practices.

## Features

- Secure login with bcrypt password hashing (admin/staff roles)
- Add, view, and search products
- Sell products with automatic stock deduction
- Low stock alerts based on per-product reorder levels
- Sales reports (daily / monthly / yearly) with CSV export
- Input validation and centralized error handling

## Architecture

```
Inventory-Management-System/
├── main.py                 # CLI entry point
├── config/
│   └── settings.py         # Environment-based configuration
├── database/
│   ├── connection.py       # MySQL connection handler
│   ├── schema.sql          # Database schema
│   └── sample_data.sql     # Sample seed data
├── models/
│   ├── user.py             # User auth model
│   └── product.py          # Product CRUD model
├── services/
│   └── sales_service.py    # Sales + stock deduction logic
├── utils/
│   └── csv_export.py       # CSV report export
├── tests/
│   ├── test_sales_service.py
│   └── test_product_model.py
├── requirements.txt
└── .env.example
```

## Database Schema (ER Overview)

```
categories ──┐
             ├──< products >── sales
suppliers ───┘

users (independent — handles auth)
```

- **products**: SKU, name, price, quantity, reorder level, linked to category and supplier
- **sales**: linked to product, deducts stock automatically on insert
- **users**: stores bcrypt-hashed passwords and role (admin/staff)

## Installation

```bash
git clone https://github.com/Kanush-2612/Inventory-Management-System.git
cd Inventory-Management-System
pip install -r requirements.txt
```

## Configuration

1. Copy `.env.example` to `.env`
2. Fill in your MySQL credentials
3. Create the database:

```bash
mysql -u root -p < database/schema.sql
mysql -u root -p < database/sample_data.sql
```

## Usage

```bash
python main.py
```

Follow the on-screen menu to manage products, record sales, view low-stock alerts, and generate reports.

## Running Tests

```bash
python -m unittest discover -s tests -v
```

## Future Improvements

- Web-based dashboard (separate from this CLI)
- Barcode scanning integration
- Multi-warehouse support
- Purchase order workflow with supplier history

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE).

## Author

**Kanush Polineni**
GitHub: [Kanush-2612](https://github.com/Kanush-2612)
