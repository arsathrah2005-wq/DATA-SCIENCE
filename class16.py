# import sqlite3

# # Connect to SQLite DB
# conn = sqlite3.connect('user_data.db')
# cursor = conn.cursor()

# # Create a table to store user details
# cursor.execute('''
#     CREATE TABLE IF NOT EXISTS users (
#         username TEXT PRIMARY KEY,
#         full_name TEXT,
#         email TEXT,
#         age INTEGER
#     )
# ''')
# conn.commit()

# #Insert or update user (like write/overwrite)
# def write_user(username, full_name,email,age):
#     cursor.execute(''' 
#        INSERT INTO users (username, full_name, email, age)
#        VALUES (?, ?, ?, ?)
#        ON CONFLICT(username) DO UPDATE SET
#             full_name = excluded.full_name,
#             email = excluded.email,
#             age = excluded.age
#     ''', (username, full_name, email, age))
#     conn.commit()
#     print(f"User '{username}' saved or updated.\n")

# # Read user details
# def read_user(username):
#     cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
#     user = cursor.fetchone()
#     if user:
#         print(f"User: {user[0]}\nFull Name: {user[1]}\nEmail: {user[2]}\nAge: {user[3]}\n")
#         return user
#     else:
#         print(f"User '{username}' not found.\n")
#         return None


# # Test the functions
# #
# # 
# #
# # def main():
# write_user("alice", "Alice Johnson", "alice@example.com", 28)

# write_user("bob", "Bob Smith", "bob@example.com", 35)
# read_user("bob")



# # demo
# import sqlite3

# # Connect to SQLite DB
# conn = sqlite3.connect("user_data.db")
# cursor = conn.cursor()

# # Create a table to store user details
# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS users (
#         username TEXT PRIMARY KEY,
#         full_name TEXT,
#         email TEXT,
#         age INTEGER
#     )
# """)
# conn.commit()


# # Insert or update user (like write/overwrite)
# def write_user(username, full_name, email, age):
#     cursor.execute(
#         """
#         INSERT INTO users (username, full_name, email, age)
#         VALUES (?, ?, ?, ?)
#         ON CONFLICT(username) DO UPDATE SET
#             full_name = excluded.full_name,
#             email = excluded.email,
#             age = excluded.age
#     """,
#         (username, full_name, email, age),
#     )
#     conn.commit()
#     print(f"User '{username}' saved or updated.\n")


# # Read user details
# def read_user(username):
#     cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
#     user = cursor.fetchone()
#     if user:
#         print(
#             f"User: {user[0]}\nFull Name: {user[1]}\nEmail: {user[2]}\nAge: {user[3]}\n"
#         )
#         return user
#     else:
#         print(f"User '{username}' not found.\n")
#         return None


# # Read all users
# def list_all_users():
#     cursor.execute("SELECT * FROM users")
#     users = cursor.fetchall()
#     print("--- All Users in Database ---")
#     for user in users:
#         print(f"{user[0]} | {user[1]} | {user[2]} | Age: {user[3]}")
#     print()


# def main():
#     # Insert new sample data
#     write_user("nithin_v", "Nithin Varma", "nithin.varma@example.com", 29)
#     write_user("diya_s", "Diya Suresh", "diya.suresh@example.com", 23)
#     write_user("farhan_m", "Farhan Mohammed", "farhan.m@example.com", 34)

#     # Overwrite an existing user's record
#     write_user("nithin_v", "Nithin Varma", "nithin.v@example.com", 30)

#     # Read specific users
#     read_user("diya_s")
#     read_user("farhan_m")

#     # Show all stored users
#     list_all_users()


# if __name__ == "__main__":
#     main()
#     conn.close()

# import sqlite3

# # 1. Create (or connect to) the database file
# conn = sqlite3.connect("school_data.db")
# cursor = conn.cursor()

# # 2. Create a table with columns and data types
# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS students (
#         student_id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT NOT NULL,
#         department TEXT,
#         marks INTEGER,
#         email TEXT UNIQUE
#     )
# """)
# conn.commit()

# # 3. Add a new column to an existing table (if needed)
# cursor.execute("ALTER TABLE students ADD COLUMN grade TEXT")
# conn.commit()

# # 4. Check the column names and structure of the table
# cursor.execute("PRAGMA table_info(students)")
# columns = cursor.fetchall()

# print("Table Columns:")
# for col in columns:
#     # col[1] is column name, col[2] is data type
#     print(f"- {col[1]} ({col[2]})")

# conn.close()

# #demo
# import sqlite3

# # 1. Connect to (or create) the database
# conn = sqlite3.connect("shop_data.db")
# cursor = conn.cursor()

# # 2. Create a table with columns
# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS products (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT NOT NULL,
#         category TEXT,
#         price REAL,
#         stock INTEGER
#     )
# """)

# # 3. Insert a single row
# cursor.execute(
#     """
#     INSERT INTO products (name, category, price, stock)
#     VALUES (?, ?, ?, ?)
# """,
#     ("Wireless Mouse", "Accessories", 599.0, 25),
# )

# # 4. Insert multiple rows at once
# items = [
#     ("Mechanical Keyboard", "Accessories", 1899.0, 12),
#     ("USB-C Hub", "Electronics", 1299.0, 18),
#     ("Laptop Stand", "Workspace", 849.0, 30),
# ]

# cursor.executemany(
#     """
#     INSERT INTO products (name, category, price, stock)
#     VALUES (?, ?, ?, ?)
# """,
#     items,
# )

# # Save changes to the database
# conn.commit()

# # 5. View inserted data
# cursor.execute("SELECT * FROM products")
# rows = cursor.fetchall()

# print("Inserted Products:")
# for row in rows:
#     print(row)

# conn.close()

#demo
import sqlite3

# 1. Connect to (or create) the mobile shop database
conn = sqlite3.connect("mobile_shop.db")
cursor = conn.cursor()

# 2. Create table for Mobile Phones (brands, models, price, stock)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS mobiles (
        mobile_id INTEGER PRIMARY KEY AUTOINCREMENT,
        brand TEXT NOT NULL,
        model TEXT NOT NULL,
        price REAL NOT NULL,
        stock INTEGER NOT NULL
    )
""")

# 3. Create table for Accessories (brand, accessory type, compatible/model, price, stock)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS accessories (
        accessory_id INTEGER PRIMARY KEY AUTOINCREMENT,
        brand TEXT NOT NULL,
        item_name TEXT NOT NULL,
        price REAL NOT NULL,
        stock INTEGER NOT NULL
    )
""")

# 4. Insert Mobile brands and models
mobile_items = [
    ("Samsung", "Galaxy S24", 64999.0, 8),
    ("Apple", "iPhone 15", 69900.0, 6),
    ("OnePlus", "Nord CE 4", 24999.0, 12),
    ("Vivo", "V30", 33999.0, 10),
    ("Redmi", "Note 13 Pro", 21999.0, 15),
]

cursor.executemany(
    """
    INSERT INTO mobiles (brand, model, price, stock)
    VALUES (?, ?, ?, ?)
""",
    mobile_items,
)

# 5. Insert Mobile Accessories
accessory_items = [
    ("Boat", "Airdopes TWS Earbuds", 1299.0, 25),
    ("Spigen", "Shockproof Back Cover", 799.0, 30),
    ("Anker", "30W Fast Charger Adapter", 1499.0, 18),
    ("Belkin", "Tempered Glass Screen Protector", 499.0, 40),
    ("JBL", "Type-C Wired Earphones", 699.0, 20),
]

cursor.executemany(
    """
    INSERT INTO accessories (brand, item_name, price, stock)
    VALUES (?, ?, ?, ?)
""",
    accessory_items,
)

# Save changes
conn.commit()

# View all Mobiles
print("=== Mobiles Available ===")
cursor.execute("SELECT mobile_id, brand, model, price, stock FROM mobiles")
for row in cursor.fetchall():
    print(
        f"ID: {row[0]} | Brand: {row[1]} | Model: {row[2]} | Price: Rs.{row[3]} | Stock: {row[4]}"
    )

# View all Accessories
print("\n=== Accessories Available ===")
cursor.execute("SELECT accessory_id, brand, item_name, price, stock FROM accessories")
for row in cursor.fetchall():
    print(
        f"ID: {row[0]} | Brand: {row[1]} | Item: {row[2]} | Price: Rs.{row[3]} | Stock: {row[4]}"
    )