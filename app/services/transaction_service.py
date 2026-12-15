from app.enum.transaction import TransactionType, TransactionCategory
from app.repositories.transaction_repository import FileBasedTransactionRepository
from decimal import Decimal

from app.schemas.transaction import FinancialSummaryResponse


class TransactionNotFoundError(Exception):
    pass

class TransactionService:
    def __init__(self, repository: FileBasedTransactionRepository):
        self.repository = repository

    def create_transaction(self, data):
        return self.repository.create(data.model_dump())

    def get_all_transaction(self, offset: int = 0, limit: int = 0):
        transactions, total = self.repository.get_all(offset, limit)
        return {
            "transactions": transactions,
            "limit": limit,
            "offset": offset,
            "total": total
        }
    def get_transaction(self, transaction_id: int):
        transaction = self.repository.get_by_id(transaction_id=transaction_id)
        if transaction is None:
            raise TransactionNotFoundError("Transaction not found")
        return transaction

    def update_transaction(self, transaction_id: int, data):
        transaction = self.repository.update(transaction_id=transaction_id, data=data.model_dump())
        if transaction is None:
            raise TransactionNotFoundError("Transaction not found")
        return transaction

    def delete_transaction(self, transaction_id: int):
        transaction = self.repository.delete(transaction_id=transaction_id)
        if not transaction:
            raise TransactionNotFoundError("Transaction not found")
        return {"message": "Transaction deleted successfully"}

    def filter_transactions_by_type(self, transaction_type: TransactionType,  offset: int = 0, limit: int = 10):
        transactions,total = self.repository.filter_by_type(transaction_type=transaction_type, offset=offset, limit=limit)
        return {
            "transactions": transactions,
            "limit": limit,
            "offset": offset,
            "total": total
        }

    def filter_transactions_by_category(self, transaction_category: TransactionCategory,  offset: int = 0, limit: int = 10):
        transactions,total = self.repository.filter_by_category(transaction_category=transaction_category, offset=offset, limit=limit)
        return {
            "transactions": transactions,
            "limit": limit,
            "offset": offset,
            "total": total
        }

    def get_financial_summary(self) -> dict[str, Decimal | int]:
        transactions = self.repository.read_all()
        total_income = sum((transaction.amount for transaction in transactions if transaction.transaction_type==TransactionType.INCOME),Decimal("0.00"))
        total_expenses = sum((transaction.amount for transaction in transactions if transaction.transaction_type==TransactionType.EXPENSE),Decimal("0.00"))
        return {
            "total_income": total_income,
            "total_expenses": total_expenses,
            "balance": total_income - total_expenses,
            "total_transactions": len(transactions)
        }


