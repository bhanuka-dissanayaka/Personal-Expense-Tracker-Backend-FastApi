from dataclasses import dataclass
from decimal import Decimal
from datetime import date
from app.enum.transaction import TransactionType, TransactionCategory


@dataclass
class Transaction:
    id:int
    title: str
    amount: Decimal
    transaction_type: TransactionType
    category: TransactionCategory
    description: str
    date: date

