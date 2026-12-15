from datetime import datetime, date
from decimal import Decimal
from typing import List

from pydantic import BaseModel, Field, field_validator, model_validator, ConfigDict

from app.enum.transaction import TransactionType, TransactionCategory, INCOME_CATEGORIES, EXPENSE_CATEGORIES


class TransactionBase(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    amount: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    transaction_type: TransactionType
    category: TransactionCategory
    description: str = Field(max_length=200)
    date: date

    @field_validator("title", mode="before")
    @classmethod
    def clean_title(cls, value):
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("title")
    @classmethod
    def title_must_have_letters(cls, value):
        if value.isdigit():
            raise ValueError("Title Cannot contain only numbers")
        return value

    @field_validator("transaction_type","category", mode="before")
    @classmethod
    def normalize_enum_text(cls, value):
        if isinstance(value,str):
            return value.strip().upper()
        return value

    @model_validator(mode="after")
    def category_matches_type(self):
        if self.transaction_type == TransactionType.INCOME:
            allowed = INCOME_CATEGORIES
        else:
            allowed = EXPENSE_CATEGORIES
        if self.category not in allowed:
            raise ValueError(
                f"Category {self.category.value} is not valid for "
                f"{self.transaction_type.value} transactions"
            )
        return self

    @model_validator(mode="after")
    def date_not_in_future(self):
        if self.date > date.today():
            raise ValueError("Transaction date cannot be in the future")
        return self

class TransactionCreate(TransactionBase):
    pass

class TransactionUpdate(TransactionBase):
    pass

class TransactionResponse(TransactionBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class TransactionListResponse(BaseModel):
    transactions: List[TransactionResponse]
    total: int
    limit: int
    offset: int

class FinancialSummaryResponse(BaseModel):
    total_income: Decimal
    total_expenses: Decimal
    balance: Decimal
    total_transactions: int

class DeleteResponse(BaseModel):
    message: str