# Project Based on a Expense Tracker...

import sqlite3

conn = sqlite3.connect("expense.db")
cursor = conn.cursor() 

print("!!Welcome to the Expence Tracker!!")

while True:
    print(" \n ====Menu====")
    print("1. Add Expense")
    print("2. View all Expense")
    print("3. View all Total Expenses")
    print("4. Edit Expense")
    print("5. Delete Expense")
    print("6. Search Expense")
    print("7. Exit")

    Choice = input("Please enter the Choice : ")

## =====Menu=====
# 1. Add Expense:
    if(Choice == "1"):
        Date = input("Enter the Date on which Expense is done : ")
        Category = input("Enter the Category on which Expense is done : ")
        Description = input("Enter the Expense Description : ")
        Amount = float(input("Enter the Expense Amount : "))

        cursor.execute("""
        INSERT INTO expenses(date, category, description, amount)
        VALUES (?, ?, ?, ?)
        """, (Date, Category, Description, Amount))

        conn.commit() 
        print(" \n Expense is added successfully")

# 2. View all Expense:
    elif(Choice == "2"):
        cursor.execute("SELECT * FROM expenses")

        expenses = cursor.fetchall()

        if len(expenses) == 0:
            print("No expenses found")
        else:
            print("Here, are your all expenses \n")
            count = 1

            for expense in expenses:
                print(
                f"Expense Number {count}: "
                f"Date = {expense[1]}, "
                f"Category = {expense[2]}, "
                f"Description = {expense[3]}, "
                f"Amount = {expense[4]}"
                )
                print(expense)
                print()
                count = count + 1

# 3. View all Total Expenses:
    elif(Choice == "3"):
        cursor.execute("SELECT SUM(amount) FROM expenses")

        total = cursor.fetchone()[0] 

        if total is None:
            total = 0

        print(" \n Total Expense =", total)

# 4. Edit Expense:
    elif(Choice == "4"):
        expense_id = int(input("Enter the ID which you want to be editted : "))

        cursor.execute("""
            SELECT * FROM expenses
            where id = ?
            """, (expense_id,))        

        expense = cursor.fetchone()

        if(expense is None):
            print("Expense not Found")
        else:
            print("Expense Found")
            print(expense)
            print("\n==== Edit Menu ====")
            print("1. Edit Date")
            print("2. Edit Category")
            print("3. Edit Description")
            print("4. Edit Amount")

            edit_choice=int(input("Enter the Choice : ")) 

            if(edit_choice == 1):
                New_Date = input("Enter the New Date : ")

                cursor.execute("""
                                UPDATE expenses
                                SET date = ?
                                WHERE id = ?
                                """, (New_Date, expense_id))

            elif(edit_choice == 2):
                New_Category = input("Enter the New Category : ")
    
                cursor.execute("""
                                UPDATE expenses
                                SET category = ?
                                WHERE id = ?
                                """, (New_Category, expense_id))                

            elif(edit_choice == 3):
                New_Description = input("Enter the New Descrption : ")
    
                cursor.execute("""
                                UPDATE expenses
                                SET description = ?
                                WHERE id = ?
                                """, (New_Description, expense_id))                

            elif(edit_choice == 4):
                New_Amount = float(input("Enter the New Amount : "))
    
                cursor.execute("""
                                UPDATE expenses
                                SET amount = ?
                                WHERE id = ?
                                """, (New_Amount, expense_id))                                

            else:
                print("Invalid Choice")
                continue

            conn.commit()
            print("Expense Updated Successfully! \n")
            print(expense)
       
# 5. Delete Expense:
    elif(Choice == "5"):
        expense_id = int(input("Enter the ID that should be Deleted : "))

        cursor.execute("""
                        SELECT * FROM expenses
                        where id = ?
                        """, (expense_id,))
        
        expense = cursor.fetchone()

        if(expense is None):
            print("Expense Not Found")
        else:
            print(expense)

            confirm = input("Are you sure want to delete the Expense (Y/N) : ")

            if confirm.upper() == "Y":
                cursor.execute("""DELETE FROM expenses
                                where id = ?
                               """, (expense_id,))
                conn.commit()
                print("Expense Successfully Deleted")
            else:
                print("Expense not Deleted")
        
# 6. Search Expense:
    elif(Choice == "6"):
        print("\n======Search Menu======")
        print("1. Search by Date")
        print("2. Search by Category")

        search_choice = input("Enter the choice : ")

        if(search_choice == "1"):
            date = input("Enter Date : ")

            cursor.execute(""" SELECT * FROM expenses
                        WHERE date = ?
                            """, (date,))
            
            expense = cursor.fetchall()

            if not expense:
                print("Date not Found")
            else:
                print("Date Found \n")
                print(expense)

        elif(search_choice == "2"):
            Category = input("Enter Category : ")   

            cursor.execute("""
            SELECT COUNT(*)
            FROM expenses
            WHERE category = ?
            """, (Category,))                      

            result = cursor.fetchone()             

            count = result[0]                       

            print("Total Number of Expenses :", count)

            cursor.execute("""
                            SELECT * FROM expenses
                            WHERE category = ?
                        """, (Category,))
            
            expense = cursor.fetchall()

            if not expense:
                print("Category not Found")
            else:
                print("Category Found \n")
                print(expense)

        else:
            print("You Enter Anything Invalid!! Please Check Again.")

# 7. Exit:
    elif(Choice == "7"):
        conn.close() 
        print("Thank You...For using our Application \n ")
        break

    else:
        print("Invalid Choice...Try Again")

# Thank You...The End...!