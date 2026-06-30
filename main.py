"""Smart Inventory Management System — CLI entry point."""

import logging
from getpass import getpass

from colorama import Fore, Style, init as colorama_init
from tabulate import tabulate

from models.user import User
from models.product import Product
from services.sales_service import record_sale, sales_summary, InsufficientStockError
from utils.csv_export import export_to_csv

colorama_init(autoreset=True)
logging.basicConfig(level=logging.INFO)


def login() -> User | None:
    print(Fore.CYAN + "=== Smart Inventory Management System ===")
    username = input("Username: ")
    password = getpass("Password: ")
    user = User.authenticate(username, password)
    if user is None:
        print(Fore.RED + "Invalid credentials.")
        return None
    print(Fore.GREEN + f"Welcome, {user.username} ({user.role})")
    return user


def view_products() -> None:
    products = Product.get_all()
    if not products:
        print(Fore.YELLOW + "No products found.")
        return
    print(tabulate(products, headers="keys", tablefmt="grid"))


def add_product() -> None:
    sku = input("SKU: ")
    name = input("Name: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    reorder_level = int(input("Reorder level [5]: ") or 5)
    pid = Product.create(sku=sku, name=name, price=price, quantity=quantity, reorder_level=reorder_level)
    print(Fore.GREEN + f"Product created with ID {pid}")


def sell_product() -> None:
    product_id = int(input("Product ID: "))
    quantity = int(input("Quantity to sell: "))
    try:
        sale_id = record_sale(product_id, quantity)
        print(Fore.GREEN + f"Sale recorded (ID {sale_id})")
    except (ValueError, InsufficientStockError) as e:
        print(Fore.RED + str(e))


def low_stock_alert() -> None:
    items = Product.low_stock()
    if not items:
        print(Fore.GREEN + "All stock levels are healthy.")
        return
    print(Fore.YELLOW + "Low stock items:")
    print(tabulate(items, headers="keys", tablefmt="grid"))


def view_sales_report() -> None:
    period = input("Period (daily/monthly/yearly) [daily]: ") or "daily"
    data = sales_summary(period)
    if not data:
        print(Fore.YELLOW + "No sales data available.")
        return
    print(tabulate(data, headers="keys", tablefmt="grid"))
    if input("Export to CSV? (y/n): ").lower() == "y":
        path = export_to_csv(data, f"sales_{period}.csv")
        print(Fore.GREEN + f"Exported to {path}")


MENU = """
1. View all products
2. Add product
3. Sell product
4. Low stock alerts
5. Sales report
6. Exit
"""


def main() -> None:
    user = login()
    if user is None:
        return

    actions = {
        "1": view_products,
        "2": add_product,
        "3": sell_product,
        "4": low_stock_alert,
        "5": view_sales_report,
    }

    while True:
        print(Style.BRIGHT + MENU)
        choice = input("Choose an option: ").strip()
        if choice == "6":
            print(Fore.CYAN + "Goodbye!")
            break
        action = actions.get(choice)
        if action is None:
            print(Fore.RED + "Invalid option.")
            continue
        try:
            action()
        except Exception as e:
            print(Fore.RED + f"Error: {e}")


if __name__ == "__main__":
    main()
