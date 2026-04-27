import sqlite3
import random
from datetime import datetime

# Database setup
conn = sqlite3.connect("supermart.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS bills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    phone TEXT,
    total REAL,
    date TEXT
)
""")

products = [
    ("Rice", 60), ("Milk", 25), ("Bread", 30), ("Eggs", 6),
    ("Sugar", 40), ("Salt", 20), ("Oil", 120), ("Tea", 150),
    ("Soap", 35), ("Shampoo", 120), ("Toothpaste", 90),
    ("Biscuits", 20), ("Chips", 25), ("Juice", 50),
    ("Cold Drink", 40), ("Ice Cream", 60), ("Dal", 70),
    ("Maggi", 15), ("Detergent", 110), ("Tissue", 30),
    ("Butter", 55), ("Cheese", 80), ("Coffee", 200),
    ("Spices", 90), ("Flour", 45)
]

def generate_bill(name, phone):
    width = 45
    print("\n" + "=" * width)
    print("🛒 SUPER MART".center(width))
    print("Bangalore - 560001".center(width))
    print("=" * width)

    print(f"Customer: {name}")
    print(f"Phone   : {phone}")
    print(f"Date    : {datetime.now().strftime('%d-%m-%Y %H:%M')}")
    print("-" * width)

    print(f"{'Item':15}{'Qty':5}{'Price':10}{'Total':10}")
    print("-" * width)

    total = 0
    items = random.sample(products, 25)

    for item, price in items:
        qty = random.randint(1, 3)
        cost = qty * price
        total += cost
        print(f"{item:15}{qty:<5}{price:<10}{cost:<10}")

    print("-" * width)

    gst = round(total * 0.05, 2)
    final_total = round(total + gst, 2)

    print(f"{'Sub Total':25} ₹{total}")
    print(f"{'GST (5%)':25} ₹{gst}")
    print("=" * width)
    print(f"{'TOTAL':25} ₹{final_total}")
    print("=" * width)

    # Save to DB
    cursor.execute(
        "INSERT INTO bills (customer_name, phone, total, date) VALUES (?, ?, ?, ?)",
        (name, phone, final_total, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    conn.commit()

def show_stats():
    cursor.execute("SELECT COUNT(*), SUM(total) FROM bills")
    count, revenue = cursor.fetchone()

    print("\n📊 STORE STATS")
    print("Customers:", count)
    print("Total Revenue: ₹", revenue if revenue else 0)

def clear_if_needed():
    cursor.execute("SELECT COUNT(*) FROM bills")
    count = cursor.fetchone()[0]

    if count >= 50:
        print("\n⚠️ 50 customers reached. Clearing database...")
        cursor.execute("DELETE FROM bills")
        conn.commit()
        print("✅ Database cleared!")

# Main loop
while True:
    print("\n1. New Bill")
    print("2. Show Stats")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == '1':
        name = input("Enter Customer Name: ")
        phone = input("Enter Phone Number: ")
        generate_bill(name, phone)
        clear_if_needed()

    elif choice == '2':
        show_stats()

    elif choice == '3':
        break

    else:
        print("Invalid choice!")

conn.close()