import sqlite3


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


class ExpenseTracker:

    
    categories = ["Food", "Travel", "Bills", "Miscellaneous"]
    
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
            print("No expense found.")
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
                        WHERE expense_id = ?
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
        cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category;
        """)

        rows = cursor.fetchall()

        if not rows:
            print("No expenses found.")
        else:
            for category,total in rows:
                print(f"{category} : ₹{total}")

    def monthly_summ(self):
        date = input("Enter the month you want the expense for (MM-YYYY):")

        cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
        WHERE SUBSTR(date , 4, 7) = ?;
        """,(date,))

        row = cursor.fetchone()
        if row[0] is None:
            print("No expenses found.")
        else:
            print(f"The monthly expense for the month of {date} is ₹{row[0]}")
          

    def menu(self):
        while True:
            print("1. View all Expenses")
            print("2. Add an expense")
            print("3. Update an expense")
            print("4. Delete an expense")
            print("5. Category summary")
            print("6. Monthly summary")
            print("7. Exit")
            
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
                print("Goodbye!")
                break

            else:
                print("Enter valid command.")
                


tracker = ExpenseTracker()
tracker.menu()

connection.close()