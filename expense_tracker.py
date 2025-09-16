import sqlite3
import csv
from datetime import datetime

# Database connection
conn = sqlite3.connect('expenses.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        category TEXT NOT NULL,
        amount REAL NOT NULL,
        description TEXT
    )
''')
conn.commit()

def add_expense():
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if not date:
        date = datetime.now().strftime('%Y-%m-%d')
    
    category = input("Enter category: ").strip()
    amount = float(input("Enter amount: "))
    description = input("Enter description: ").strip()
    
    cursor.execute("INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)",
                   (date, category, amount, description))
    conn.commit()
    print("Expense added successfully!")

def view_expenses():
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
    expenses = cursor.fetchall()
    
    if not expenses:
        print("No expenses found.")
        return
    
    print(f"{'ID':<5} {'Date':<12} {'Category':<15} {'Amount':<10} {'Description'}")
    print("-" * 60)
    for expense in expenses:
        print(f"{expense[0]:<5} {expense[1]:<12} {expense[2]:<15} ${expense[3]:<9.2f} {expense[4]}")

def view_totals():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC")
    totals = cursor.fetchall()
    
    if not totals:
        print("No expenses found.")
        return
    
    print("Total by Category:")
    print(f"{'Category':<15} {'Total'}")
    print("-" * 25)
    for category, total in totals:
        print(f"{category:<15} ${total:.2f}")

def export_csv():
    cursor.execute("SELECT * FROM expenses ORDER BY date")
    expenses = cursor.fetchall()
    
    with open('expenses_export.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['ID', 'Date', 'Category', 'Amount', 'Description'])
        writer.writerows(expenses)
    
    print("Expenses exported to expenses_export.csv")

def menu():
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Totals by Category")
        print("4. Export to CSV")
        print("5. Exit")
        
        choice = input("Choose an option: ").strip()
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            view_totals()
        elif choice == '4':
            export_csv()
        elif choice == '5':
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    menu()
    conn.close()