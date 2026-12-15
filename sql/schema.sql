-- Retail banking schema (SQLite / PostgreSQL compatible)

CREATE TABLE customers (
    customer_id       TEXT PRIMARY KEY,
    city              TEXT NOT NULL,
    age               INTEGER,
    gender            CHAR(1),
    account_open_date DATE,
    has_loan          INTEGER CHECK (has_loan IN (0, 1))
);

CREATE TABLE transactions (
    tx_id       INTEGER PRIMARY KEY,
    customer_id TEXT NOT NULL REFERENCES customers(customer_id),
    tx_date     DATE NOT NULL,
    amount_xaf  NUMERIC NOT NULL CHECK (amount_xaf > 0),
    channel     TEXT NOT NULL,
    direction   TEXT CHECK (direction IN ('debit', 'credit'))
);

CREATE INDEX idx_tx_customer_date ON transactions (customer_id, tx_date);
