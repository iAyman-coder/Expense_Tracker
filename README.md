# Expense Tracker 💵


**Video demo:** https://youtu.be/3jXLQLE6yhw


## Description

This is  my final project for the CS50 Python cource.

This is a simple command-line application that helps you track your income and expenses. It allows you to log your financial transactions, set a budget for different spending categories, view detailed reports, and even visualize your data with charts.

The program works by storing all your financial data in simple **CSV files**. This makes it easy to view and manage your data directly, without needing a complex database. When you run the program, it presents you with a command prompt where you can enter commands to perform different actions.


## Getting Started

### Prerequisites

To run this program, you need to have **Python** installed on your system. You also need to install the following libraries:

  * `tabulate`
  * `matplotlib`
  * `pandas`

You can install these by running the command found in the **requirements.txt** file.

### How to Run

Once you have the prerequisites installed, simply run the **project.py** file from your terminal:

```bash
python project.py
```


## Available Commands

The program works via a set of predefined commands. It's important to be careful with spelling. Here are the commands you can use:

  * `expense`: Records a new expense. The program will ask for the date, amount, category, if it's a recurring payment, and the payment method.
  * `income`: Records a new income. The program will ask for the date, amount, and source of the income.
  * `wallet`: Shows your current financial balance, calculated from your total incomes and expenses.
  * `report`: Displays a detailed table of either your expenses or incomes.
  * `set budget`: Sets a spending limit for a specific category.
  * `plot`: Generates a bar chart to visualize your expenses by category or your incomes over time.
  * `help`: Gets the instructions for the program
  * `close`: Exits the program.


## File Descriptions

  * `project.py`: This is the main program file. It contains all the functions that handle user interaction, data processing, and file management.
  * `test_project.py`: This file contains unit tests for the main functions in **project.py**. These tests ensure that the core logic of the program, such as recording expenses and calculating the wallet balance, is working correctly.
  * `requirements.txt`: This file lists all the necessary Python libraries that need to be installed for the program to run properly.


## Function Descriptions

### `main()`

This is the heart of the program. It provides the command-line interface, continuously taking user input and calling the appropriate functions to execute the requested command.

### `init_files()`

This function runs at the start of the program to ensure that the necessary CSV files (`Expenses.csv`, `Incomes.csv`, and `Budget.csv`) exist. If any of these files are missing, it automatically creates them with the correct headers.

### `expenses()`

This function prompts the user for information about a new expense and saves it to the **Expenses.csv** file. It also checks if the expense is recurring and automatically logs it as a recurring payment if the date matches.

### `income()`

This function handles the recording of new income. It asks the user for the income details and saves them to the **Incomes.csv** file.

### `wallet()`

This function reads both the **Incomes.csv** and **Expenses.csv** files to calculate your net financial balance and reports whether you have a positive balance or are in debt.

### `reports()`

This function gives the user the option to view their expenses or incomes in a clear, formatted table using the `tabulate` library.

### `set_budget()`

This function allows you to set a budget limit for a specific spending category, which is then saved to the **Budget.csv** file.

### `report_budget(category)`

This function checks if you have set a budget for a given category and reports your current spending progress towards that budget. It will issue a warning if you have exceeded the limit.

### `recurring_payment()`

This function is called by the `expenses()` function. It checks if any recurring payments are due based on their last recorded date and automatically adds a new entry for them.

### `plot_data()`

This function uses the `matplotlib` and `pandas` libraries to create and display a bar chart. It can show either your total expenses per category or your incomes over time, helping you visualize your financial habits.

### `help_user()`

This function prints the instructions for the user. It prints the set commands and tells the user what each command do.
Also, it warns the user about spelling mistakes.

## Design Choices

In the `expenses()`, `income()`, and `set_budget()` functions the program exits when the input of the user raises a value error in order to alert the user that the program have halted due to inputting wrong commands and that the information you have entered have not been saved.

Therefore, the user will need to run the program again to input his information correctly. And one of the things that will help the user to correct his mistake is the message that appears whenever the program exits via `sys.exit()`.

Some wrong commands doesn't halt the program because the command doesn't have anything to do with writing into the **CSV files** that contain important information, but rather is going to perform certain functionality that helps the user visualize his data.