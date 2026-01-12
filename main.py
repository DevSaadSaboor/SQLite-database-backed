from storage.sqlite_db import init_db
from service.expense_service_sql import (
    add_expenses_by_categoty_name,
    list_expenses,
    delete_expense,
    get_categories,
    category_summary_report,
    delete_category_by_name,
    expense_summary_by_date_range,
    update_expense
)

RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[36m"
GREEN = "\033[32m"
RED = "\033[31m"


def print_expenses(expenses):
    if not expenses:
        print(RED + "NO EXPENSES YET" + RESET)
        return

    print(BOLD + CYAN + f"{'ID':<4} {'DATE':<12} {'CATEGORY':<14} {'AMOUNT':<10} NOTE" + RESET)
    print("-" * 60)

    for e in expenses:
        print(
            f"{e['id']:<4} "
            f"{e.get('date',''):<12} "
            f"{e.get('category_name',''):<14} "
            f"{float(e['amount']):<10.2f} "
            f"{e.get('note','')}"
        )


def main():
    init_db()

    while True:
        print(BOLD + CYAN + "SQLITE MODE" + RESET)
        print("1) ADD EXPENSE")
        print("2) SHOW EXPENSES")
        print("3) DELETE EXPENSE")
        print("4) UPDATE EXPENSE")

        print("5) SHOW CATEGORIES")
        print("6) Category Summary Report")
        print("7) Delte Category by name")
        print("8) Expense Summary by Date Range")
        print("9) EXIT")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            amount = input("AMOUNT: ")
            category = input("CATEGORY NAME: ")
            note = input("NOTE (optional): ") or None
            date = input("DATE (YYYY-MM-DD) (optional): ") or None

            ok, msg = add_expenses_by_categoty_name(amount, category, note, date)
            print((GREEN if ok else RED) + msg + RESET)
            

        elif choice == "2":
            print_expenses(list_expenses())


        elif choice == "3":
            exp_id = int(input("EXPENSE ID: "))
            ok, msg = delete_expense(exp_id)
            print((GREEN if ok else RED) + msg + RESET)


        elif choice == "4":
            try:
                expense_id  = int(input("Enter the category id want to update ").strip())

            except ValueError:
                print(RED + "Invalid ID. Please enter a number." + RESET)
                continue

            fields = {}

            # Updating Amount
            ans = input("Update amount  y/n ").strip().lower()

            if ans != 'n':
                amount = input("Enter new amount ")

                fields["amount"] = amount

            # updating categories
            ans = input("Update categories y/n ").strip().lower()
            if ans != 'n':
                category = input("Update category name ")

                fields["category"] = category

            # updating note

            ans = input("Update note  y/n ").strip().lower()
            if ans != 'n':
                note = input("Update note text ")

                fields["note"] = note

            # Updating date

            ans = input("Update Date y/n ").strip().lower()
            if ans != 'n':
                date  = input("Update new date in YYYY-MM-DD ")

                fields["date"] = date

            ok,msg  = update_expense(expense_id, fields)
            if ok:
                print(GREEN + msg + RESET)
            else:
                print(RED + msg + RESET)


        elif choice == "5":
            for c in get_categories():
                print(f"{c['id']} - {c['name']}")

        elif choice == "6":
            ok,msg,row = category_summary_report()
            if not ok:
                print(msg)
                return
            print("\nCategory Summary")
            print("-" * 40)
            print(f"{'Category':15} {'Total':10} {'Count':10}")
            print("-" * 40)

            for category_id,name,total,count in row:
                print(f"{name:15} {total:<10.2f} {count:<10}")

            
        elif choice == "7":
            name = input("Enter the category name want to delete")

            confirm = input(f"Are you sure you want to delete '{name}'? (y/n): ").strip().lower()


            if confirm != 'y':
                print("cancelled")
                continue    
            ok,msg = delete_category_by_name(name)
            print(msg)

        elif choice == "8":


            start_date = input("Enter start date (YYYY-MM-DD): ").strip()
            end_date = input("Enter end date (YYYY-MM-DD): ").strip()
            ok, msg, total, count = expense_summary_by_date_range(start_date, end_date)
            if not ok:
                print(msg)
                continue

            print("\nExpense Summary")
            print("-" * 40)
            print(f"From:  {start_date}")
            print(f"To:    {end_date}")
            print(f"Total: {total:.2f}")
            print(f"Count: {count}")
            print("-" * 40)


        elif choice == "9":
            break


if __name__ == "__main__":
    main()
