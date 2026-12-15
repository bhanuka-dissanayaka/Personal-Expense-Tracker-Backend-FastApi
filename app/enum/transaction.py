from enum import Enum

class TransactionType(str, Enum):
    INCOME = "INCOME"
    EXPENSE = "EXPENSE"

class TransactionCategory(Enum):
    SALARY = "SALARY"
    BUSINESS = "BUSINESS"
    INVESTMENT = "INVESTMENT"
    FOOD = "FOOD"
    TRANSPORT = "TRANSPORT"
    EDUCATION = "EDUCATION"
    ENTERTAINMENT = "ENTERTAINMENT"
    HEALTH = "HEALTH"
    SHOPPING = "SHOPPING"
    BILLS = "BILLS"
    OTHER = "OTHER"

INCOME_CATEGORIES = {
    TransactionCategory.SALARY,
    TransactionCategory.BUSINESS,
    TransactionCategory.INVESTMENT,
    TransactionCategory.OTHER,
}

EXPENSE_CATEGORIES = {
    TransactionCategory.FOOD,
    TransactionCategory.TRANSPORT,
    TransactionCategory.EDUCATION,
    TransactionCategory.ENTERTAINMENT,
    TransactionCategory.HEALTH,
    TransactionCategory.SHOPPING,
    TransactionCategory.BILLS,
    TransactionCategory.OTHER,
}