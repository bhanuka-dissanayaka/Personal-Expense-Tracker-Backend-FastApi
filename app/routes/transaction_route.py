from email.policy import default
from fastapi import HTTPException, status
from typing import List

from fastapi import APIRouter
from fastapi.params import Query
from starlette import status

from app.enum.transaction import TransactionType, TransactionCategory
from app.repositories.transaction_repository import FileBasedTransactionRepository
from app.schemas.transaction import TransactionResponse, TransactionCreate, TransactionListResponse, TransactionUpdate, \
    DeleteResponse, FinancialSummaryResponse
from app.services.transaction_service import TransactionService, TransactionNotFoundError

router = APIRouter(tags=["Transactions"])

transaction_service = TransactionService(repository=FileBasedTransactionRepository())


@router.post("/transactions", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
def create_transaction(transaction: TransactionCreate):
    return transaction_service.create_transaction(data= transaction)

@router.get("/transactions" , response_model= TransactionListResponse, status_code=status.HTTP_200_OK)
def get_all_transactions(offset: int = Query(default=0, ge=0), limit: int = Query(default=10, ge=1, le=50)):
    return transaction_service.get_all_transaction(offset=offset, limit=limit)

@router.get("/transactions/{transaction_id}", response_model=TransactionResponse)
def get_transaction(transaction_id: int):
    try:
        return transaction_service.get_transaction(transaction_id)

    except TransactionNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc)
        )

@router.put("/transactions/{transaction_id}", response_model=TransactionResponse)
def update_transaction(transaction_id: int, transaction: TransactionUpdate):
    try:
        return transaction_service.update_transaction(transaction_id=transaction_id, data=transaction)
    except TransactionNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc)
        )

@router.delete("/transactions/{transaction_id}", response_model=DeleteResponse)
def delete_transaction(transaction_id: int):
    try:
        return transaction_service.delete_transaction(transaction_id=transaction_id)
    except TransactionNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc)
        )

@router.get("/transactions/type/{transaction_type}", response_model=TransactionListResponse)
def filter_by_type(
    transaction_type: TransactionType,
    offset: int = Query(default=0, le=0),
    limit: int = Query(default=10, ge=1, le=50)
):
    return transaction_service.filter_transactions_by_type(transaction_type,offset=offset, limit=limit)


@router.get("/transactions/category/{transaction_category}", response_model=TransactionListResponse)
def filter_by_type(
    transaction_category: TransactionCategory,
    offset: int = Query(default=0, le=0),
    limit: int = Query(default=10, ge=1, le=50)
):
    return transaction_service.filter_transactions_by_category(transaction_category=transaction_category,offset=offset, limit=limit)

@router.get("/summary}", response_model=FinancialSummaryResponse)
def get_summary():
    return transaction_service.get_financial_summary()
