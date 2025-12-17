import pytest
import os
import csv
from project import add_transaction, calculate_summary, spending_by_category

# Sample test data
SAMPLE_TRANSACTIONS = [
    {'date': '2024-01-01', 'amount': 1000.0, 'category': 'salary', 'description': 'Monthly salary'},
    {'date': '2024-01-02', 'amount': -50.0, 'category': 'food', 'description': 'Grocery shopping'},
    {'date': '2024-01-03', 'amount': -100.0, 'category': 'rent', 'description': 'Apartment rent'},
    {'date': '2024-01-04', 'amount': 200.0, 'category': 'freelance', 'description': 'Web design project'},
    {'date': '2024-01-05', 'amount': -25.0, 'category': 'food', 'description': ''},
    {'date': '2024-01-06', 'amount': -30.0, 'category': 'transport', 'description': 'Bus'}
]

def test_add_transaction():
    transactions = []
    transactions = add_transaction(transactions, '2024-01-01', 100.0, 'Salary', 'Test income')
    assert len(transactions) == 1
    assert transactions[0]['amount'] == 100.0
    assert transactions[0]['category'] == 'salary'
    assert transactions[0]['description'] == 'Test income'

    transactions = add_transaction(transactions, '2024-01-02', -50.0, '  FOOD  ', '')
    assert len(transactions) == 2
    assert transactions[1]['amount'] == -50.0
    assert transactions[1]['category'] == 'food'
    assert transactions[1]['description'] == ''

def test_calculate_summary():
    summary = calculate_summary(SAMPLE_TRANSACTIONS)
    assert summary['total_income'] == 1200.0
    assert summary['total_expenses'] == 205.0
    assert summary['net_balance'] == 995.0
    assert summary['transaction_count'] == 6

    empty_summary = calculate_summary([])
    assert empty_summary['total_income'] == 0.0
    assert empty_summary['total_expenses'] == 0.0
    assert empty_summary['net_balance'] == 0.0
    assert empty_summary['transaction_count'] == 0

def test_spending_by_category():
    category_spending = spending_by_category(SAMPLE_TRANSACTIONS)
    assert 'salary' not in category_spending
    assert 'freelance' not in category_spending
    assert category_spending['food'] == 75.0
    assert category_spending['rent'] == 100.0
    assert category_spending['transport'] == 30.0
    only_income = [
        {'date': '2024-01-01', 'amount': 500.0, 'category': 'salary', 'description': ''}
    ]
    no_expense_categories = spending_by_category(only_income)
    assert no_expense_categories == {}
    empty_categories = spending_by_category([])
    assert empty_categories == {}