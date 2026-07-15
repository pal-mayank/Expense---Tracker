#Learning Git Branches
import json #Merge practice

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
        for expense in self.expenses:
            if expense_id == expense.expense_id:
                return expense
        return None
    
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
        new_expense_id = max([expense.expense_id for expense in self.expenses],default = 0) + 1
        self.expenses.append(Expense(new_expense_id,c.capitalize(),amount,date,description))
        print("Expense added successfully.")

    def view_expenses(self):
        if len(self.expenses) == 0:
            print("No expenses found.")
        else:
            for expense in self.expenses:
                print(expense)

    def delete_expense(self):
        expense = self.search_expense()
        if expense is None:
            print("No expense found.")
            return
        else:
            self.expenses.remove(expense)
            print("Expense deleted successfully.")

    
    def update_expense(self):
        expense = self.search_expense()
        if expense is None:
            print("No expense such found.")
        else:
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
                        expense.amount = amount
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
                            expense.category = "Food"
                        elif category == 2:
                            expense.category = "Travel"
                        elif category == 3:
                            expense.category = "Bills"
                        elif category == 4:
                            expense.category = "Miscellaneous"
                        elif category == 5:
                            new_category = input("Enter the title of the new category:")
                            expense.category = new_category
                            self.categories.append(new_category.capitalize())
                        else:
                            print("Enter valid option.")
                        break
                    
                    elif command == 3:
                        description = input("Enter the description :")
                        expense.description = description
                        break

                    elif command == 4:
                        date = input("Enter the date (DD-MM-YYYY) : ")
                        expense.date = date
                        print("Date updated successfully.")
                        break

                    else:
                        print("Enter valid commmand.")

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