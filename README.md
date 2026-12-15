# Personal Expense Tracker -- Backend

A REST API backend for managing personal income and expenses. The
application is built with **FastAPI** and uses **Pydantic** for request
validation. Transaction data is stored in a local JSON file.

## Features

-   Create, view, update, and delete transactions.
-   Classify transactions as **INCOME** or **EXPENSE**.
-   Categorize transactions using enums.
-   Validate incoming data with Pydantic.
-   Calculate a financial summary: total income, total expenses,
    balance, and transaction count.
-   Retrieve transactions using pagination (`offset` and `limit`).
-   Store transaction data in a JSON file.

## Technologies

-   Python
-   FastAPI
-   Pydantic
-   Uvicorn
-   JSON file storage

## Project Structure

``` text
project-root/
├── app/
│   ├── main.py
│   ├── enums/
│   ├── models/
│   │   └── transaction.py
│   ├── schemas/
│   │   └── transaction.py
│   ├── repositories/
│   │   └── transaction_repository.py
│   ├── services/
│   │   └── transaction_service.py
│   ├── routes/
│   │   └── transaction_route.py
│   └── storage/
│       └── transactions.txt
├── requirements.txt
└── README.md
```

The exact filenames may differ depending on your implementation.

## Architecture

  -----------------------------------------------------------------------
  Layer                               Responsibility
  ----------------------------------- -----------------------------------
  Routes                              Receive HTTP requests, call the
                                      service layer, and return API
                                      responses.

  Schemas                             Define request and response
                                      structures and validate input using
                                      Pydantic.

  Services                            Implement application logic, such
                                      as calculating financial summaries.

  Repositories                        Read and write transaction data in
                                      the JSON storage file.

  Models                              Represent transactions inside the
                                      application.

  Enums                               Define allowed transaction types
                                      and categories.
  -----------------------------------------------------------------------

## Getting Started

### 1. Clone the repository

``` bash
git clone https://github.com/bhanuka-dissanayaka/Personal-Expense-Tracker-Backend-FastApi.git
cd Personal-Expense-Tracker-Backend-FastApi
```

### 2. Create a virtual environment

``` bash
python -m venv .venv
```

Activate it:

**Windows (Command Prompt):**

``` bash
.venv\Scripts\activate
```

**Windows (PowerShell):**

``` powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

``` bash
source .venv/bin/activate
```

### 3. Install dependencies

If the project includes `requirements.txt`:

``` bash
pip install -r requirements.txt
```

Otherwise, install the main packages:

``` bash
pip install fastapi uvicorn
```

### 4. Run the application

Run this command from the project root:

``` bash
uvicorn app.main:app --reload
```

The API will normally be available at:

``` text
http://127.0.0.1:8000
```

## API Documentation

When the application is running, FastAPI provides interactive API
documentation:

-   Swagger UI: http://127.0.0.1:8000/docs
-   ReDoc: http://127.0.0.1:8000/redoc

Use these pages to view the registered endpoints, inspect request
schemas, and send test requests.

## Transaction Data

A transaction contains fields such as:

  Field                Description
  -------------------- --------------------------------
  `id`                 Unique transaction identifier.
  `title`              Short transaction title.
  `amount`             Transaction amount.
  `transaction_type`   `INCOME` or `EXPENSE`.
  `category`           Transaction category.
  `description`        Transaction description.
  `date`               Transaction date.

Amounts use Python's `Decimal` type to avoid common floating-point
precision issues when working with money.

Transaction types and categories are defined using enums. The schemas
validate transaction data, including the relationship between a
transaction type and its category.

## Validation and Error Responses

Pydantic validates request data before the route function processes it.
If request validation fails, FastAPI automatically returns a **422
Unprocessable Entity** response containing validation details.

Other application errors, such as requesting a transaction that does not
exist, should be handled by the application's exception-handling logic.

## Pagination

If the transaction-list endpoint supports pagination, it uses:

-   `offset`: Number of records to skip.
-   `limit`: Maximum number of records to return.

For example, `offset=0` and `limit=10` request the first ten records.
Check the interactive API documentation for the exact endpoint and
available query parameters.

## Storage

Transaction records are stored in:

``` text
app/storage/transactions.txt
```

The file contains JSON data even though its extension is `.txt`. Keep a
backup if it contains data you want to preserve.

This project uses file-based storage. It is suitable for a small
learning project, but it does not provide the concurrency, querying, or
scaling capabilities of a database-backed system.

## Notes

-   Run Uvicorn from the project root so that the `app` package can be
    imported.
-   Do not commit your virtual environment or private environment files.
-   Do not commit personal transaction data if the repository is public.
-   Update this README if you change the project structure, endpoint
    paths, or storage method.
