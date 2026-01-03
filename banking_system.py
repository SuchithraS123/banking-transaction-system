import sqlite3

conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

print("Connected to database")
 
# CUSTOMER TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS customer (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    mobile_number TEXT
)
""")

# ACCOUNT TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS account (
    account_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    balance REAL,
    FOREIGN KEY (customer_id) REFERENCES customer(customer_id)
)
""")

# TRANSACTION TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS bank_transaction (
    transaction_id INTEGER PRIMARY KEY,
    account_id INTEGER,
    transaction_type TEXT,
    amount REAL,
    status TEXT,
    FOREIGN KEY (account_id) REFERENCES account(account_id)
)
""")

conn.commit()
print("Tables created successfully")

# Insert sample customer
cursor.execute("INSERT OR IGNORE INTO customer VALUES (1, 'Suchithra', '8217218975')")

# Insert sample account
cursor.execute("INSERT OR IGNORE INTO account VALUES (101, 1, 5000)")

conn.commit()
print("Sample data inserted")

def credit(account_id, amount):
    cursor.execute("SELECT balance FROM account WHERE account_id=?", (account_id,))
    balance = cursor.fetchone()[0]

    new_balance = balance + amount
    cursor.execute("UPDATE account SET balance=? WHERE account_id=?", (new_balance, account_id))

    cursor.execute(
        "INSERT INTO bank_transaction (account_id, transaction_type, amount, status) VALUES (?, ?, ?, ?)",
        (account_id, "CREDIT", amount, "SUCCESS")
    )

    conn.commit()
    print("Credit successful. New balance:", new_balance)

def debit(account_id, amount):
    cursor.execute("SELECT balance FROM account WHERE account_id=?", (account_id,))
    balance = cursor.fetchone()[0]

    if balance >= amount:
        new_balance = balance - amount
        cursor.execute("UPDATE account SET balance=? WHERE account_id=?", (new_balance, account_id))

        cursor.execute(
            "INSERT INTO bank_transaction (account_id, transaction_type, amount, status) VALUES (?, ?, ?, ?)",
            (account_id, "DEBIT", amount, "SUCCESS")
        )

        conn.commit()
        print("Debit successful. New balance:", new_balance)
    else:
        cursor.execute(
            "INSERT INTO bank_transaction (account_id, transaction_type, amount, status) VALUES (?, ?, ?, ?)",
            (account_id, "DEBIT", amount, "FAILED")
        )

        conn.commit()
        print("Insufficient balance. Transaction failed.")

def check_balance(account_id):
    cursor.execute("SELECT balance FROM account WHERE account_id=?", (account_id,))
    balance = cursor.fetchone()[0]
    print("Current balance:", balance)



credit(101, 2000)
debit(101, 3000)
debit(101, 6000)
check_balance(101)
