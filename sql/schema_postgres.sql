-- PostgreSQL schema for a simple loan portfolio monitoring model.
CREATE TABLE borrowers (
    borrower_id BIGINT PRIMARY KEY,
    borrower_segment TEXT NOT NULL
);

CREATE TABLE loans (
    loan_id BIGINT PRIMARY KEY,
    borrower_id BIGINT NOT NULL REFERENCES borrowers(borrower_id),
    disbursement_date DATE NOT NULL,
    principal_amount NUMERIC(14,2) NOT NULL CHECK (principal_amount >= 0),
    outstanding_balance NUMERIC(14,2) NOT NULL CHECK (outstanding_balance >= 0),
    status TEXT NOT NULL
);

CREATE TABLE instalments (
    instalment_id BIGINT PRIMARY KEY,
    loan_id BIGINT NOT NULL REFERENCES loans(loan_id),
    due_date DATE NOT NULL,
    amount_due NUMERIC(14,2) NOT NULL CHECK (amount_due >= 0),
    amount_paid NUMERIC(14,2) NOT NULL DEFAULT 0 CHECK (amount_paid >= 0),
    paid_date DATE
);

CREATE INDEX idx_instalments_due_date ON instalments(due_date);
CREATE INDEX idx_loans_status ON loans(status);

-- Account-level arrears position at a reporting date.
-- Replace :report_date with a bound parameter in your SQL client.
SELECT l.loan_id, l.borrower_id, l.outstanding_balance,
       MAX(CASE WHEN i.amount_paid < i.amount_due
                THEN (:report_date::date - i.due_date) ELSE 0 END) AS days_past_due
FROM loans l
LEFT JOIN instalments i ON i.loan_id = l.loan_id
GROUP BY l.loan_id, l.borrower_id, l.outstanding_balance;
