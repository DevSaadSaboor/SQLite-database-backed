from storage.db import get_connection
import sqlite3

def list_categories():
     """
    Returns categories as a list of dicts:
    [{"id": 1, "name": "food"}, ...]
    """
     conn = get_connection()
     cur = conn.cursor()

     cur.execute('select id , name from categories order by name ASC')
     rows = cur.fetchall()

     conn.close()
     return [{"id": row[0], "name": row[1]} for row in rows]



def add_category(name):
     connection = get_connection()
     cur = connection.cursor()
     cur.execute(
        "INSERT INTO categories (name) VALUES (?)",(name.strip().lower(),))   
     connection.commit()
     new_id = cur.lastrowid
     connection.close()
     return new_id


def add_expense(amount: float,category_id : int):
     # open database connection
     # create cursor
     # insert expense name and category_id into expense table
     # commit changes
     # get newly created expense id
     # close connection
     # reurn id 

     connection = get_connection()
     cur = connection.cursor()

     try:
          cur.execute("INSERT INTO EXPENSES (amount, category_id) VALUES (?, ?)", (amount,category_id))
          connection.commit()
          new_id = cur.lastrowid
     except sqlite3.IntegrityError:
          new_id = None
     finally:
          connection.close()
     return new_id

def list_expense_with_categroy():
     # open database connection
     # create cursor 
     # run select with join between expenses and categories 
     # fetch all rows 
     # Close connection
     # convert row into list of dicts
     # return results

     connection = get_connection()
     cur = connection.cursor()

     cur.execute(
     """
     SELECT expenses.id, expenses.amount, categories.name  
     FROM expenses 
     JOIN CATEGORIES  
     on EXPENSES.CATEGORY_ID  = categories.id
     """
     )
     rows = cur.fetchall()
     connection.close()
     result = []
     for row in rows:
          expense = {
               "id" : row[0],
               "amount" : row[1],
               "categories" : row[2]
          }
          result.append(expense)
     
     return result

# Using List Comprehension 
#       return [
#         {
#             "id": row[0],
#             "amount": row[1],
#             "category": row[2]
#         }
#         for row in rows
#     ]

     
     

     
     






















# def add_category(name:str) -> int:
#      conn = get_connection()
#      cur =conn.cursor()

#      cur.execute("INSERT INTO categories (name) VALUES (?)", (name.strip().lower(),))
#      conn.commit()

#      new_id = cur.lastrowid
#      conn.close()
#      return new_id