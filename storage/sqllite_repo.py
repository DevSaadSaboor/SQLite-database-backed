from storage.sqlite_db import get_connection
import sqlite3



def get_category_summary():
     connection = get_connection()
     cur = connection.cursor()
     cur.execute(
     """
     select c.id, c.name , coalesce(sum(e.amount),0) as total_amount,
     count(e.id) as expense_count
     from categories c 
     left join expenses e  
     on e.category_id = c.id
     group by c.name, c.id
     order by total_amount desc
     """
     )

     row = cur.fetchall()
     connection.close()
     return row


def get_expense_by_id(expense_id):
     connection = get_connection()
     cur = connection.cursor()

     cur.execute(
          "Select id,amount,category_id,note,date from expenses where id = ? ",(expense_id,)
     )
     row = cur.fetchone()
     connection.close()

     
     return row

def update_expenses(expense_id: int, fields: dict) -> bool:
    if not fields:
        return False

    allowed = {"amount", "category_id", "note", "date"}
    clean_field = {}

    for key, value in fields.items():
        key = key.strip()
        if key in allowed:
            clean_field[key] = value

    if not clean_field:
        return False

    set_parts = []
    values = []

    for key, value in clean_field.items():
        set_parts.append(f"{key} = ?")
        values.append(value)

    set_clause = ", ".join(set_parts)
    sql = f"UPDATE expenses SET {set_clause} WHERE id = ?"
    values.append(expense_id)

    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(sql, values)
        conn.commit()
        return cur.rowcount > 0
    except Exception:
        return False
    finally:
        conn.close()




def get_or_create_categoty_id(name :str) -> int:
     clean_name = name.strip().lower()

     cat_id = add_category(clean_name)
     if cat_id is not None:
          return cat_id
     
     existing_id = get_category_id_by_name(clean_name)
     if existing_id is None:
          raise RuntimeError('Category insert failed and category not found')
     return existing_id

def get_category_id_by_name(name:str) -> int | None:
     connection = get_connection()
     cur = connection.cursor()

     cur.execute(
     "SELECT id FROM categories WHERE name = ?",(name.strip().lower(),)
     )

     row = cur.fetchone( )    
     connection.close()  

     if row is None:
          return None
     
     return row[0]

def count_expenses_for_category(category_id):
     connection = get_connection()
     cur = connection.cursor()

     cur.execute(
     " Select count(*) from expenses where category_id = ?", (category_id,)
     )

     row = cur.fetchone()

     connection.close()
     
     return row[0]


def get_total_expenses_by_date_range(start_date, end_date):
     connection = get_connection()
     cur = connection.cursor()

     cur.execute(
     """
     SELECT coalesce(sum(amount),0) as total_amount,
     count(id) as expense_count
     from expenses
     where date between ? and ? ;
     """,(start_date,end_date)
     )

     row = cur.fetchone()
     connection.close()
     return row[0], row[1]






     

def delete_category_by_id(category_id):
     connection = get_connection()
     cur = connection.cursor()
     cur.execute(
          "delete from categories where id = ?", (category_id,)
     )
     connection.commit()

     row = cur.rowcount > 0 
     connection.close()

     return row


def list_expenses():
     connection = get_connection()
     cur = connection.cursor()

     cur.execute (
          "SELECT ID,AMOUNT ,Category_id from EXPENSES"
     )
     rows = cur.fetchall()
     connection.close()
     result = []
     for row in rows:
          expneses = {
               'Id' : row[0],
               'amount' : row[1],
               'category_id' : row[2] 
          }
         
          result.append(expneses)
     return result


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



def add_category(name: str):
     connection = get_connection()
     cur = connection.cursor()
     try:
         

         cur.execute(
          "INSERT INTO categories (name) VALUES (?)",(name.strip().lower(),))   
         connection.commit()
         new_id = cur.lastrowid

     except sqlite3.IntegrityError:
          new_id = None
     finally:
          connection.close()

     return new_id  

     

def add_expense(amount: float,category_id : int, note: str , date: str):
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
          cur.execute(
            """
            INSERT INTO expenses (amount, category_id, note, date)
            VALUES (?, ?, ?, ?)
            """,
            (amount, category_id, note, date)
          )
          connection.commit()
          new_id = cur.lastrowid
     except sqlite3.IntegrityError:
          new_id = None
     finally:
          connection.close()
     return new_id


def delete_expense_with_id(expense_id: int):
     connection = get_connection()
     cur = connection.cursor()

     try:
          cur.execute(
          "Delete from expenses where id = ? ", (expense_id,) 
          )
          connection.commit()
          deleted = cur.rowcount
     except:
          sqlite3.Error
          deleted = 0
     finally:
          connection.close()

     return deleted > 0 
     


def list_expense_with_categroy():

     connection = get_connection()
     cur = connection.cursor()

     # cur.execute(
     # """
     # SELECT expenses.id, expenses.amount, categories.name  
     # FROM expenses 
     # JOIN CATEGORIES  
     # on EXPENSES.CATEGORY_ID  = categories.id
     # """
     # )

     cur.execute(
     """
     SELECT
     e.id,
     e.date,
     c.name AS category_name,
     e.amount,
     e.note
     FROM expenses e
     JOIN categories c 
     ON c.id = e.category_id
     ORDER BY e.date DESC, e.id DESC
    """
    )

     rows = cur.fetchall()
     connection.close()
     result = []
     for row in rows:
          expense = {
            "id": row[0],
            "date": row[1],
            "category_name": row[2],
            "amount": row[3],
            "note": row[4],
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

     
     

     
     

# def update_epense(expense_id : int , fields:dict):
     if not fields:
          return False
     

     allowed = {'amount', 'category_id', 'note', 'date'}

     clean_field = {}


     for key,value in fields.items():
          if key in allowed:
               clean_field[key] = value

     
     if not clean_field:
          return False
     

     set_part = []

     for key,value in clean_field.items():
          set_part.append("key = ?")
     set_clause = ",".join(set_part)

     sql = f"UPDATE expenses SET {set_clause} where id = ?"


     values = list(clean_field.values())
     values.append(expense_id)

     connection = get_connection()
     cur = connection.cursor()
     
     cur.execute(sql,values)

     connection.commit()

     row =  cur.rowcount > 0
     connection.close()
     
     return row







     



















