from datetime import date, timedelta
from tabulate import tabulate
import matplotlib.pyplot as plt
import pandas as pd
from sys import exit
import csv
import os

def main():
    """
    the surface of the program.
    it initalizes the neccassary files and acts as the user interface.
    it takes command from the user and executes the suitable function.
    keeps working until the user commands it to close.
    """
    while True:
        init_files()
        command = input("💰: ").lower()
        if command == "expense":
            expenses()
        elif command == "income":
            income()
        elif command == "wallet":
            print(wallet())
        elif command == "report":
            print(reports())
        elif command == "set budget":
            set_budget()
        elif command == "plot":
            plot_data()
        elif command == "close":
            exit("Closed successfully")
        elif command == "help":
            help_user()
        else:
            print("Unsupported command")
            print("Did you misspell the command?")

def init_files():
    """
    creates the neccessary CSV files that are important for the porgram.
    always checks if they still exist or not.
    if a file is lost or deleted it only creates that file not all the files.
    """
    # checks whether the neccessary files exist or not
    file_exist1 = os.path.isfile("Expenses.csv")
    file_exist2 = os.path.isfile("Incomes.csv")
    file_exist3 = os.path.isfile("Budget.csv")
    # guides the user if it is his first time using the program
    if (not file_exist1) and (not file_exist2) and (not file_exist3):
        help_user()
    # creates the file if it doesn't exit with the recquired field names
    if not file_exist1:
        with open("Expenses.csv", "w") as exp:
            headers = ["date", "amount", "category", "recursion", "method"]
            writer = csv.DictWriter(exp, fieldnames=headers)
            writer.writeheader()
    if not file_exist2:
        with open("Incomes.csv", "w") as inc:
            headers = ["date", "amount", "source"]
            writer = csv.DictWriter(inc, fieldnames=headers)
            writer.writeheader()
    if not file_exist3:
        with open("Budget.csv", "w") as bud:
            headers = ["category", "limit"]
            writer = csv.DictWriter(bud, fieldnames=headers)
            writer.writeheader()

def expenses():
    """
    takes information from the user about the payment.
    saves those information properly in the suitable CSV file.
    calls the recurring_payment() function to automatically repay recurring payments.
    calls report_budget() function to inform the user about the budget that he has set for the inputted category.
    """
    # gets the date of the spent money and exits if the date is inputted in a wrong format
    try:
        d = input("Date: ").lower()
        if d == "today":
            dt = date.today()
        else:
            dt = date.fromisoformat(d)
    except ValueError:
        print("Information not saved!!!")
        exit("Wrong formatting. You should input either 'today' or a date in the form: YYYY-MM-DD")
    # gets the money payed and exits if the input is not an integer
    try:
        amount = int(input("Amount: "))
    except ValueError:
        print("Information not saved!!!")
        exit("You should input an integer as the 'Amount' not anything else")
    # gets the category that the money was spent in
    category = input("Category: ").capitalize()
    # saves if the payment is renewable or not
    recursion = input("Recurring (yes/no)? ").lower()
    # records the payment method of the spent money
    method = input("Payment method: ").capitalize()
    # stores the information acquired from the user in a CSV file
    with open("Expenses.csv", "a") as exp:
        headers = ["date", "amount", "category", "recursion", "method"]
        writer = csv.DictWriter(exp, fieldnames=headers)
        writer.writerow({"date":dt, 
                         "amount":amount, 
                         "category":category, 
                         "recursion":recursion, 
                         "method":method})
    # records the recurring payments automatically when the payment day is today
    recurring_payment()
    # tells the user if he has a budget on the category he is spending money on
    # if there is a budget it tells him the balance if there is not nothing shows in the terminal
    print(report_budget(category))

def income():
    """
    takes information from the user about the money that he acquired.
    saved those information in the suitable CSV file.
    """
    # gets the date of the acquired money and exits if the inputted date is in a wrong format
    try:
        d = input("Date: ").lower()
        if d == "today":
            dt = date.today()
        else:
            dt = date.fromisoformat(d)
    except ValueError:
        print("Information not saved!!!")
        exit("Wrong formatting. You should input either 'today' or a date in the form: YYYY-MM-DD")
    # gets the amount of the acquired money and exits if the input is not an integer
    try:
        amount = int(input("Amount: "))
    except ValueError:
        print("Information not saved!!!")
        exit("You should input an integer as the 'Amount' not anything else")
    # gets the source of the income 
    source = input("Source: ").capitalize()
    # saves the information in a CSV file
    with open("Incomes.csv", "a") as inc:
        headers = ["date", "amount", "source"]
        writer = csv.DictWriter(inc, fieldnames=headers)
        writer.writerow({"date":dt, 
                         "amount":amount, 
                         "source":source})

def wallet():
    """_summary_
    accesses the incomes and expenses CSV files in order to get how much money do the user still have.
    it reports to the user if he still has money or if he is in debt.
    Returns:
        str: the status of his financial balance
    """
    # initalizes an empty list to store the amount of money acquired
    income = []
    # initalizes an empty list to store the amount of money spent
    expense = []
    # access the CSV files to get the neccessary information
    with open("Incomes.csv", "r") as inc, open("Expenses.csv", "r") as exp:
        reader1, reader2 = csv.DictReader(inc), csv.DictReader(exp)
        for row in reader1:
            income.append(int(row["amount"]))
        for row2 in reader2:
            expense.append(int(row2["amount"]))
    # adds the elements of both lists
    sum1, sum2 = sum(income), sum(expense)
    # gets the money that we still have
    total = sum1 - sum2
    # checks if we still have money or if we are in debt
    if total >= 0: 
        return f"you have {total}$ in your wallet"
    elif total < 0:
        return f"you are {total}$ in debt"

def reports():
    """_summary_
    creates ascii_art tables to show the record of expenses or incomes that the user has inputted previously
    it warns the user if he misspelled or entered a wrong command
    Returns:
        tabulate: the record of the user's expenses or incomes
        str: warns the user that his input is not a vlid one
    """
    # gets the type of report the user wants to see
    kind = input("(Expenses/Incomes)? ").lower()
    # give the report of the money spent
    if kind == "expenses":
        # initalizes an empty list to get the information from the files in the form of dictionaries
        rows = []
        # access the files to get the neccessary information
        with open("Expenses.csv", "r") as exp:
            reader = csv.DictReader(exp)
            for row in reader:
                rows.append(row)
        # generates the desired content table
        table = tabulate(rows, headers="keys", tablefmt="psql")
        return table
    # give the report on the money acquired
    elif kind == "incomes":
        # initalizes an empty list to get the information from the files in the form of dictionaries
        rows = []
        # access the files to get the neccessary information
        with open("Incomes.csv", "r") as inc:
            reader = csv.DictReader(inc)
            for row in reader:
                rows.append(row)
        # generates the desired content table
        table = tabulate(rows, headers="keys", tablefmt="psql")
        return table
    # alerts the user that his input is not valid
    else:
        return("Not valid type. Did you misspell your command?")

def set_budget():
    """
    takes information from the user about the budget he wants to set.
    saves those information in a suitable CSV file.
    """
    # gets the categors that you want to set budget for
    category = input("Category: ").capitalize()
    # gets the limit that you want to set that category for
    try:
        limit = int(input("Limit: "))
    except ValueError:
        print("Information not saved!!!")
        exit("You should input an integer as the 'limit' not anything else")
    # stores the budget in a CSV file
    with open("Budget.csv", "a") as bud:
        headers = ["category", "limit"]
        writer = csv.DictWriter(bud, fieldnames=headers)
        writer.writerow({"category": category, 
                         "limit": limit})

def report_budget(category):
    """_summary_
    it accesses the expenses and budget CSV files in order to get neccessary information.
    it reports the status of the budget if it exists.
    it doesn't show anything if the category is not set to a certain budget.
    Args:
        category (str): the name of the category that we want to check its budget (if it exists)

    Returns:
        str: either reporting the status of the budget if it exists or returning an empty stirng if there is no budget
    """
    # gets the category that you want to get its set budget
    category = category.capitalize()
    # initalizes a variable to get the total amount
    total = 0
    # initalizes a variable to get the set limit for that category
    limit = 0
    # access the expenses and budget files to get the neccessary information
    with open("Budget.csv", "r") as bud, open("Expenses.csv", "r") as exp:
        reader1, reader2 = csv.DictReader(bud), csv.DictReader(exp)
        bud_flag = False
        # checks if there is a budget on a category
        for row1 in reader1:
            if row1["category"] == category:
                bud_flag = True
                limit += int(row1["limit"])
                break
        # gets the total amount of money spent on that category
        for row2 in reader2:
            if row2["category"] == category:
                total += int(row2["amount"])
    # gives a budget report if there is a budget set on that category
    if bud_flag:
        # calculates the percentage used from the budget
        per = round((total/limit)*100)
        # checks if we still within the budget or if we have exceeded it
        if per <= 100:
            return f"{category} - {total}/{limit} ({per}%)used"
        elif per > 100:
            return f"WARNING! you have exceeded the budget - {total}/{limit}"
    # if there is not a budget on the category it returns and empty string
    else:
        return ""

def recurring_payment():
    """
    it accesses the expenses CSV file to get neccessary information.
    it checks if the category is recurring and records the payment automatically.
    it checks if it is time to pay or not.
    """
    # initalizes an empty list to collect the categories that reoccur and needs to be repaid
    rec_expen = []
    # access the expenses file to get the neccessary information
    with open("Expenses.csv", "r") as exp:
        reader = csv.DictReader(exp)
        for row in reader:
            # checks if the payment is a recurring one
            if row["recursion"] == "yes":
                rec_expen.append(row)
    # loops through the filtered payments (recurring payments)
    for i in rec_expen:
        # gets the date of the last payment and compares it to today's date to see if it is time to pay
        dt1, dt2 = date.fromisoformat(i["date"]), date.today()
        dy = (dt2 - dt1).days
        # checks if the time has come to repay
        if 28 <= dy <= 32:
            # stores the new payment in the correct CSV file
            with open("Expenses.csv", "a") as exp:
                headers = ["date", "amount", "category", "recursion", "method"]
                writer = csv.DictWriter(exp, fieldnames=headers)
                writer.writerow({"date":dt2, 
                                 "amount":i["amount"], 
                                 "category":i["category"], 
                                 "recursion":i["recursion"], 
                                 "method":i["method"]})

def plot_data():
    """
    takes input from the user to output the desired diagram.
    it represents the whole history of expenses or incomes as plot diagram.
    it alerts the user if his input was invalid.
    """
    # gets the specific type you want to see its diagram
    kind = input("Plot (Expenses/Incomes)? ").lower()
    # gives the diagram of the money spent
    if kind == "expenses":
        # opens the file and reads it
        exp = pd.read_csv("Expenses.csv")
        # gets the total payments of a certain category
        aggregated_data = exp.groupby("category")["amount"].sum().reset_index()
        # variables to set values for the x and y axis
        x = aggregated_data["category"]
        y = aggregated_data["amount"]
        # creates the diagram
        fig, ax = plt.subplots()
        ax.bar(x,y)
        # gives a name to the diagram
        ax.set_title("Expenses Diagram")
        # gives a name to the x axis
        ax.set_xlabel("Category")
        # gives a name to the y axis
        ax.set_ylabel("Total Amount")
        # rotates the labels of the x axis so that they don't overlap
        plt.xticks(rotation=45, ha="right")
        # adjust layout to prevent labels from being cut off
        plt.tight_layout()
        # draw grid lines for the y axis only
        ax.grid(axis="y")
        # shows the generated diagram
        plt.show()
    # gives the diagram of the money acquired
    elif kind == "incomes":
        # opens the file and reads it
        inc = pd.read_csv("Incomes.csv")
        # creates ticks for the x axis so the date and the source of the income appear
        inc["x_labels"] = inc["date"] + "-" + inc["source"]
        # variables to set values for the x and y axis
        x = inc["x_labels"]
        y = inc["amount"]
        # creates the diagram
        fig, ax = plt.subplots()
        bars = ax.bar(x,y)
        # gives a name to the diagram
        ax.set_title("Incomes Diagram")
        # gives a name to the x axis
        ax.set_xlabel("Date")
        # gives a name to the y axis
        ax.set_ylabel("Total Amount")
        # draw gird lines for the y axis only
        ax.grid(axis="y")
        # rotates the labels of the x axis so they don't overlap
        plt.xticks(rotation=45, ha="right")
        # adjust layout to prevent labels from being cut off
        plt.tight_layout()
        # shows the generated diagram
        plt.show()
    # alerts the user that his input is not valid
    else:
        print("Not a valid type. Did you misspell your command?")

def help_user():
    print("=============================================== Expense Tracker ===============================================")
    print()
    print("Commands Guide:")
    print(
        """ 
expense -> to record expense information
income -> to record income information
wallet -> to get how much money do you still have (or how much you are in debt)
report -> to get a talbe of the records of your expenses or incomes
set budget -> to set a budget for a certain category
plot -> to get a graph of the expenses and incomes that you have inputted previously
help -> to get the instructions for the program
close -> to close the app
        """
    )
    print("WARNING!!!")
    print("You should be careful about your spelling")
    print("In any field that asks for the date you should input either 'today' or a date with the format YYYY-MM-DD")
    print("===============================================================================================================")


if __name__ == "__main__":
    main()