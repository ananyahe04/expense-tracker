import sqlite3

DB_NAME = "expenses.db"   #DB_NAME is a variable that holds the database file name. 
CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Health", "Entertainment", "Other"]

def get_connection(): #opens the database so that it can be utilized.
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row   # lets us use e["amount"] instead of e[3] , makes rows behave like dictionary
    return conn


def init_db(): # creates the table the first time the website runs
    conn = get_connection()
    conn.execute("""               
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,            
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT
        )
    """) # id,date,category,amount and description are the columns.
    conn.commit()  # saves the changes permanently.
    conn.close()   # closes the connection.


def add_expense(date, category, amount, description):  # basically , adds a new row [id not mentioned because it is automatic] , terms inside () are called parameters and must be passed by p3
    conn = get_connection()
    conn.execute(
        "INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)",
        (date, category, amount, description),
    )  # the ? signify the data that must be taken from the user 
    conn.commit() 
    conn.close()


def get_all_expenses():  
    conn = get_connection()
    rows = conn.execute("SELECT * FROM expenses ORDER BY date DESC, id DESC").fetchall() # '*' means all columns , order by = sort by , latest date first and new id stores as the new first row
    conn.close()
    return rows


def get_expense(expense_id): # returns one expense by its id. 
    conn = get_connection()
    row = conn.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,)).fetchone()
    conn.close()
    return row


def update_expense(expense_id, date, category, amount, description): # changes an existing expense. 
    conn = get_connection()
    conn.execute(
        "UPDATE expenses SET date = ?, category = ?, amount = ?, description = ? WHERE id = ?",
        (date, category, amount, description, expense_id),
    )
    conn.commit()
    conn.close()


def delete_expense(expense_id):
    conn = get_connection()
    conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()







#  conn = get-connection ---> to connect the fucntion with the tabular database 
#  conn.execute()---> to  make changes in tabular database usinf basic SQL 
#  conn.commit ---> to save changes permanently 
#  conn.close ---> to close the particular connection
# returns a variable only when something has been SELECTed.
# .execute , .commit and .close are methods of an object. They have predefined roles.


# PATTERNS IN THE DEFINED FUNCTIONS ABOVE 
# init_db ---> CREATE TABLE ---> commit and return nothing
# add_expenses---> INSERT ---> commit and return nothing
# get_all_expenses ---> SELECT ---> no commits and returns a list of rows
# get_expense ---> SELECT...,WHERE ---> no commits and returns a single row or no row
# update_expense ---> UPDATE ---> commit and return nothing
# delete_expense ---> DELETE ---> commit and return nothing 



