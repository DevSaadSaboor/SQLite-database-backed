from storage.sqllite_repo import update_expenses,get_total_expenses_by_date_range,delete_category_by_id,count_expenses_for_category,get_category_id_by_name,get_category_summary,list_categories,add_expense,get_or_create_categoty_id,list_expense_with_categroy,delete_expense_with_id,get_expense_by_id
from datetime import datetime




def category_summary_report():
     rows = get_category_summary()

     if not rows:
          return (False,'No categories found',[])
     return (True,"category summary" , rows)


def delete_category_by_name(name):
     name = str(name).strip()
     if not name:
          return False,"Category name required"

     cat_id = get_category_id_by_name(name)
     if cat_id is None:
          return False, 'Category not found'
     

     count = count_expenses_for_category(cat_id)
     if count > 0:
          return False, "Can't delete: category has expenses. Delete/move expenses first."
     

     delete = delete_category_by_id(cat_id)

     if delete:
          return True,'Category deleted'
     
     else:
          return False,'Failed to delete '
     

def expense_summary_by_date_range(start_date, end_date):
     ok,start = validate_date(start_date)
     if not ok:
          return False, start ,0,0
     
     ok,end = validate_date(end_date)
     if not ok:
          return False,end,0,0
     
     if start > end:
          return False,  "Start date must be before or equal to end date", 0, 0
     
     total,count = get_total_expenses_by_date_range(start,end)
     return True,'summary generated', total,count



def add_expenses_by_categoty_name(amount,category_name, note = None , date = None):
        print("DEBUG: add_expense_by_categoty_name CALLED")
        print("DEBUG amount:", amount, "type:", type(amount))

        try:
            amount = float(amount)
        except(TypeError,ValueError):
            return False,'Invalid Amount'

        if amount <= 0:
            return False,'Amount should be greater than 0'
        clean_name = category_name.strip().lower()
        if not clean_name:
            return False, 'Category can not be empty'

        cat_id = get_or_create_categoty_id(clean_name)


        exp_id = add_expense(amount,cat_id,note,date)
        if exp_id is None:
            return False, "Expense could not be added"
        return True, f"expense added with id {exp_id}"


def delete_expense(expense_id):
     try:
          expense_id = int(expense_id)
     except(TypeError, ValueError):
          return False, 'Invalid ID'
     if delete_expense_with_id(expense_id):
          return True, 'Expense Deleted Successfully'
     return False, "Expense Not found"


          
     
def get_categories():
        return list_categories()


def list_expenses():
      return list_expense_with_categroy()






ALLOWED_DATE_FORMATS = [
    "%Y-%m-%d",   # 2024-02-01
    "%Y/%m/%d",   # 2024/02/01
]

def parse_date(date_str: str):
    """
    Tries multiple date formats and returns a date object.
    Returns None if invalid.
    """
    if not date_str:
        return None

    date_str = date_str.strip()

    for fmt in ALLOWED_DATE_FORMATS:
        try:
            return datetime.strptime(date_str, fmt).date()
        except ValueError:
            continue

    return None


def validate_date(date_str: str):
    """
    Validates date string.
    Returns (True, parsed_date) OR (False, error_message)
    """
    if not date_str:
        return False, "Date is required"

    parsed_date = parse_date(date_str)

    if not parsed_date:
        return False, "Invalid date. Use YYYY-MM-DD or YYYY/MM/DD"

    return True, parsed_date



def update_expense(expense_id: int, fields: dict):
    if not fields:
        return False, "No fields"

    row = get_expense_by_id(expense_id)
    if row is None:
        return False, "NOT FOUND"

    clean = {}

    if "amount" in fields:
        try:
            amount = float(fields["amount"])
        except (TypeError, ValueError):
            return False, "amount must be a number"
        if amount <= 0:
            return False, "amount should be greater than 0"
        clean["amount"] = amount

    if "note" in fields:
        clean["note"] = "" if fields["note"] is None else str(fields["note"]).strip()

    if "date" in fields:
        ok, result = validate_date(fields["date"])
        if not ok:
            return False, result
        clean["date"] = result

    if "category_name" in fields:
        name = str(fields["category_name"]).strip()
        if not name:
            return False, "category name required"
        cat_id = get_or_create_categoty_id(name)
        clean["category_id"] = cat_id

    if not clean:
        return False, "No valid fields to update"

    ok =  update_expenses(expense_id, clean)
    return (True, "Expense updated") if ok else (False, "Update failed")
     

            







    
    

