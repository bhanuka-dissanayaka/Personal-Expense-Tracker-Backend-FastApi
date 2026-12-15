import json
from datetime import datetime
from pathlib import Path
from decimal import Decimal
from typing import Any, List, Optional

from app.enum.transaction import TransactionType, TransactionCategory
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate, TransactionResponse


class FileBasedTransactionRepository:
    def __init__(self):
        self.file_path = (Path(__file__).resolve().parent.parent / "storage"/"transactions.txt")
        if not self.file_path.exists():
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            self.file_path.write_text("[]")

    def read_all(self):
        with open(self.file_path, "r") as file:
            data = json.load(file)

        transactions: List[Transaction] = []

        for item in data:
            transaction = Transaction(
                id=item["id"],
                title=item["title"],
                amount=Decimal(str(item["amount"])),
                transaction_type= TransactionType(item["transaction_type"]),
                category= TransactionCategory(item["category"]),
                description=item["description"],
                date=datetime.fromisoformat(item["date"])
            )
            transactions.append(transaction)
        return transactions

    def save_all(self, transactions):
        data = []

        for transaction in transactions:
            data.append({
                "id": transaction.id,
                "title": transaction.title,
                "amount": str(transaction.amount),
                "transaction_type": transaction.transaction_type.value,
                "category": transaction.category.value,
                "description": transaction.description,
                "date": transaction.date.isoformat()
            })

        with open(self.file_path, "w") as file:
            json.dump(data, file, indent=4)

    def create(self, data: dict[str, Any]) -> Transaction:
        transactions = self.read_all()
        new_id = max((record.id for record in transactions),default=0) + 1
        transaction = Transaction(id= new_id, **data)
        transactions.append(transaction)
        self.save_all(transactions)
        return transaction

    def get_all(self, offset: int = 0, limit: int = 10) -> tuple[list[Transaction], int]:
        transactions = self.read_all()
        total = len(transactions)
        paginated_transactions = transactions[offset:offset + limit]
        return paginated_transactions, total

    def get_by_id(self, transaction_id: int) -> Optional[Transaction]:
        transactions = self.read_all()
        for transaction in transactions:
            if transaction.id == transaction_id:
                return transaction
        return None

    def update(self, transaction_id: int, data: dict[str, Any]) -> Optional[Transaction]:
        transactions = self.read_all()
        for index,transaction in enumerate(transactions):
            if transaction.id == transaction_id:
                transactions[index] = Transaction(id=transaction_id, **data)
                self.save_all(transactions)
                return transaction
        return None

    def delete(self, transaction_id: int) -> bool:
        transactions = self.read_all()
        new_list = [transaction for transaction in transactions if transaction.id != transaction_id]
        if len(new_list) == len(transactions):
            return False
        self.save_all(transactions=new_list)
        return True

    def filter_by_type(self, transaction_type: TransactionType, offset: int = 0, limit: int = 10) -> tuple[List[Transaction], int]:
        transactions = self.read_all()
        filtered_transactions = [transaction for transaction in transactions if transaction.transaction_type == transaction_type]
        return filtered_transactions[offset: offset+limit] , len(filtered_transactions)

    def filter_by_category(self, transaction_category: TransactionCategory, offset: int = 0, limit: int = 10) -> tuple[List[Transaction], int]:
        transactions = self.read_all()
        filtered_transactions = [transaction for transaction in transactions if transaction.category == transaction_category]
        return filtered_transactions[offset: offset+limit] , len(filtered_transactions)


    # transactions = self.read_all()
    # for transaction in transactions:
    #     if transaction.id == transaction_id:
    #         transaction = Transaction(id=transaction_id, **data)
    #         self.save_all(transactions)
    #         return transaction
    # return None


