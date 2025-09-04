import pytest
import csv
import os
from datetime import date
from project import expenses, income, wallet, init_files

@pytest.fixture(autouse=True)
def test_init_files():
    files = ["Expenses.csv", "Incomes.csv", "Budget.csv"]
    for file in files:
        if os.path.exists(file):
            os.remove(file)
    
    init_files()
    
    yield
    
    for file in files:
        if os.path.exists(file):
            os.remove(file)

def test_expenses(monkeypatch):
    inputs = ["today", "50", "Groceries", "no", "Debit Card"]
    monkeypatch.setattr('builtins.input', lambda _: inputs.pop(0))
    
    expenses()
    
    with open("Expenses.csv", "r") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        assert len(rows) == 1
        assert rows[0]["date"] == date.today().isoformat()
        assert rows[0]["amount"] == "50"
        assert rows[0]["category"] == "Groceries"
        assert rows[0]["recursion"] == "no"
        assert rows[0]["method"] == "Debit card"

def test_expenses_specific_date(monkeypatch):
    inputs = ["2025-09-01", "1200", "Rent", "yes", "Bank Transfer"]
    monkeypatch.setattr('builtins.input', lambda _: inputs.pop(0))
    
    expenses()
    
    with open("Expenses.csv", "r") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        assert len(rows) == 1
        assert rows[0]["date"] == "2025-09-01"
        assert rows[0]["amount"] == "1200"
        assert rows[0]["category"] == "Rent"
        assert rows[0]["recursion"] == "yes"
        assert rows[0]["method"] == "Bank transfer"

def test_income(monkeypatch):
    inputs = ["today", "2000", "Salary"]
    monkeypatch.setattr('builtins.input', lambda _: inputs.pop(0))
    
    income()
    
    with open("Incomes.csv", "r") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        assert len(rows) == 1
        assert rows[0]["date"] == date.today().isoformat()
        assert rows[0]["amount"] == "2000"
        assert rows[0]["source"] == "Salary"

def test_income_specific_date(monkeypatch):
    inputs = ["2025-08-15", "300", "Freelance"]
    monkeypatch.setattr('builtins.input', lambda _: inputs.pop(0))

    income()

    with open("Incomes.csv", "r") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        assert len(rows) == 1
        assert rows[0]["date"] == "2025-08-15"
        assert rows[0]["amount"] == "300"
        assert rows[0]["source"] == "Freelance"

def test_wallet():
    with open("Incomes.csv", "a", newline="") as inc:
        writer = csv.DictWriter(inc, fieldnames=["date", "amount", "source"])
        writer.writerow({"date": "2025-09-01", "amount": 1500, "source": "Salary"})

    with open("Expenses.csv", "a", newline="") as exp:
        writer = csv.DictWriter(exp, fieldnames=["date", "amount", "category", "recursion", "method"])
        writer.writerow({"date": "2025-09-02", "amount": 450, "category": "Bills", "recursion": "yes", "method": "Online"})

    assert wallet() == "you have 1050$ in your wallet"

def test_wallet_debt_balance():
    with open("Incomes.csv", "a", newline="") as inc:
        writer = csv.DictWriter(inc, fieldnames=["date", "amount", "source"])
        writer.writerow({"date": "2025-09-01", "amount": 500, "source": "Part-time"})

    with open("Expenses.csv", "a", newline="") as exp:
        writer = csv.DictWriter(exp, fieldnames=["date", "amount", "category", "recursion", "method"])
        writer.writerow({"date": "2025-09-02", "amount": 750, "category": "Shopping", "recursion": "no", "method": "Credit Card"})
    
    assert wallet() == "you are -250$ in debt"