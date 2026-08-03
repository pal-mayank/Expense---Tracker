import sqlite3
import json

connection = sqlite3.connect("expenses.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    expense_id INTEGER PRIMARY KEY,
    amount REAL NOT NULL CHECK( amount > 0),
    category TEXT NOT NULL,
    date TEXT NOT NULL,
    description TEXT)
""")

connection.commit()


class Expense:

    def __init__(self,expense_id,category,amount,date,description):
        self.expense_id = expense_id
        self.category = category
        self.amount = amount
        self.date = date
        self.description = description

    def __str__(self):
        return f"Expense #{self.expense_id}\n Category : {self.category}\n Amount : ₹{self.amount}\n Description : {self.description}\n Date : {self.date}"

class ExpenseTracker:

    
    categories = ["Food", "Travel", "Bills", "Miscellaneous"]
    
    def __init__(self):
        self.expenses = []
 
    def search_expense(self):
        try:
            expense_id = int(input("Enter the Expense ID:"))
        except ValueError:
            print("Enter a valid ID.")
            return
        cursor.execute("""
        SELECT * FROM expenses
        WHERE expense_id = ?
        """,(expense_id,))

        row = cursor.fetchone()
        return row

    def add_expense(self):
        try :
            amount = float(input("Enter the amount :"))
        except ValueError:
            print("Enter the value in digits.")
            return
        
        category = input("Enter the category of your expense:")
        c = category.lower()
        found = False
        for existing_category in self.categories:
            if existing_category == c.capitalize():
                 found = True
                 break
        if not found:
             self.categories.append(c.capitalize())
        
        description = input("Description :")
        date = input("Enter the date (DD-MM-YYYY):")

        cursor.execute("""
        INSERT INTO expenses (amount,category,date,description)
        VALUES (?,?,?,?)
        """,(amount,c.capitalize(),date,description))

        connection.commit()

        print("Expense added successfully.")

    def view_expenses(self):
        cursor.execute("""
        SELECT * FROM expenses
        """)

        rows = cursor.fetchall()

        if not rows:
            print("No expenses found.")
        else:
            for expense_id,amount,category,date,description in rows:
                print(
                    f"ID : {expense_id} | "
                    f"Category : {category} |"
                    f"Amount : ₹{amount} |"
                    f"Date : {date} |"
                    f"Description : {description}"   
                    )

    def delete_expense(self):
        expense = self.search_expense()
        if expense is None:
            print("No expense found.")
            return
        
        expense_id = expense[0]

        cursor.execute("""
        DELETE FROM expenses
        WHERE expense_id = ?
         """,(expense_id,))

        connection.commit()

        print("Expense deleted successfully.")

    
    def update_expense(self):
        expense = self.search_expense()
        if expense is None:
            print("No expense such found.")
            return
        expense_id = expense[0]

        while True:
                    print("1.Amount")
                    print("2.Category")
                    print("3.Description")
                    print("4.Date")

                    try :
                        command = int(input("Enter the command:"))
                    except ValueError:
                        print("Enter valid command.")
                        return
                    if command == 1:
                        try:
                            amount = float(input("Enter the amount :"))
                        except ValueError:
                            print("Enter the amount in digits.")
                            return
                        cursor.execute("""
                        UPDATE expenses
                        SET amount = ?
                        WHERE expense_id =?
                        """,(amount,expense_id))

                        connection.commit()

                        print("Amount updated successfully.")
                        break
                    
                    elif command == 2:
                        print("1. Food")
                        print("2. Travel")
                        print("3.Bills")
                        print("4. Miscellaneous")
                        print("5. New category")
                        try:
                            category = int(input("Enter the category:"))
                        except ValueError:
                            print("Choose a valid option.")
                            return

                        if category == 1:
                            new_category = "Food"
                        elif category == 2:
                            new_category = "Travel"
                        elif category == 3:
                            new_category = "Bills"
                        elif category == 4:
                            new_category = "Miscellaneous"
                        elif category == 5:
                            new_category = input("Enter the title of the new category:")
                            self.categories.append(new_category.capitalize())
                        else:
                            print("Enter valid option.")
                            return

                        cursor.execute("""
                        UPDATE expenses
                        SET category = ?
                        WHERE expense_id = ?;
                        """,(new_category,expense_id))

                        connection.commit()
                        print("Category updated successfully.")
                        break

                    
                    elif command == 3:
                        description = input("Enter the description :")
                        cursor.execute("""
                        UPDATE expenses
                        SET description = ?
                        WHERE expense_id = ?;
                        """,(description,expense_id))

                        connection.commit()

                        print("Description updated successfully.")
                        break

                    elif command == 4:
                        date = input("Enter the date (DD-MM-YYYY) : ")
                        cursor.execute("""
                        UPDATE expenses
                        SET date =?                                                
                        WHERE expense_id = ?;
                        """,(date,expense_id))

                        connection.commit()

                        print("Date updated successfully.")
                        break

                    else:
                        print("Enter valid command.")

    def category_summ(self):
        category_total = {}
        for category in self.categories:
            category_total[category] = 0
        for expense in self.expenses:
            category_total[expense.category] = category_total[expense.category] + expense.amount
        for category , total in category_total.items():
            print(f"{category} : {total}")

    def monthly_summ(self):
        date = input("Enter the month you wwant the expense for (MM-YYYY):")
        monthly_total = 0
        for expense in self.expenses:
            date_month = expense.date[3:10]
            if date_month == date:
                monthly_total += expense.amount
        print(f"The monthly total expense for the month {date} is {monthly_total}")

    def save_data(self):
        data = {}
        for expense in self.expenses:
            data[expense.expense_id] = vars(expense)

        with open("expense.json","w") as f:
            json.dump(data,f,indent = 4)
        print("Data saved successfullly.")

    def load_data(self):
        try:
            with open("expense.json", "r") as f:
                data = json.load(f)

                self.expenses = []
                for expense_data in data.values():
                    expense = Expense(**expense_data)
                    self.expenses.append(expense)
                print("Data loaded successfully")
        
        except FileNotFoundError:
            print("No saved data found.")


            

    def menu(self):
        while True:
            print("1. View all Expenses")
            print("2. Add an expense")
            print("3. Update an expense")
            print("4. Delete an expense")
            print("5. Category summary")
            print("6. Monthly summary")
            print("7. Save")
            print("8.Load")
            print("9.Exit")
            
            try:
                command = int(input("Enter a command : "))
            except ValueError:
                print("Enter a valid command.")
                continue
            
            if command == 1:
                self.view_expenses()
            elif command == 2:
                self.add_expense()

            elif command == 3:
                self.update_expense()

            elif command == 4:
                self.delete_expense()
            
            elif command == 5:
                self.category_summ()
            
            elif command == 6:
                self.monthly_summ()
            
            elif command == 7:
                self.save_data()

            elif command == 8:
                self.load_data()

            elif command == 9:
                print("Goodbye!")
                break

            else:
                print("Enter valid comand.")
                


tracker = ExpenseTracker()
tracker.menu()