#utils/csv_generator.py

import pandas as pd
import os

os.makedirs("data", exist_ok=True)

# Customers
customers = pd.DataFrame([
    (101, 'Alice', 'Smith', '1985-03-15', 'alice.s@example.com', '555-123-4567'),
    (102, 'Bob', 'Johnson', '1978-07-22', 'bob.j@example.com', '555-987-6543'),
    (103, 'Carol', 'Williams', '1992-11-01', 'carol.w@example.com', '555-111-2222'),
    (104, 'David', 'Brown', '1965-02-28', 'david.b@example.com', '555-333-4444'),
    (105, 'Eve', 'Davis', '1980-09-10', 'eve.d@example.com', '555-555-6666'),
    (106, 'Frank', 'Miller', '1972-04-05', 'frank.m@example.com', '555-222-3333'),
    (107, 'Grace', 'Wilson', '1995-11-20', 'grace.w@example.com', '555-444-5555'),
    (108, 'Henry', 'Moore', '1960-01-01', 'henry.m@example.com', '555-666-7777'),
    (109, 'Ivy', 'Taylor', '1988-06-30', 'ivy.t@example.com', '555-888-9999'),
    (110, 'Jack', 'Anderson', '1975-02-14', 'jack.a@example.com', '555-000-1111'),
], columns=["customer_id", "first_name", "last_name", "dob", "email", "phone"])

# Policies
policies = pd.DataFrame([
    (1001, 101, 'Motor', '2023-01-01', '2024-01-01', 1200.00, 'Active'),
    (1002, 102, 'Home', '2022-06-15', '2023-06-15', 800.00, 'Lapsed'),
    (1003, 103, 'Life', '2023-03-01', '2043-03-01', 500.00, 'Active'),
    (1004, 101, 'Health', '2023-02-01', '2024-02-01', 1500.00, 'Active'),
    (1005, 104, 'Motor', '2023-04-10', '2024-04-10', 1100.00, 'Active'),
    (1006, 105, 'Home', '2023-05-01', '2024-05-01', 950.00, 'Active'),
    (1007, 106, 'Motor', '2023-07-01', '2024-07-01', 1300.00, 'Active'),
    (1008, 107, 'Health', '2023-08-01', '2024-08-01', 1600.00, 'Active'),
    (1009, 108, 'Life', '2022-09-01', '2042-09-01', 600.00, 'Active'),
    (1010, 109, 'Home', '2023-10-01', '2024-10-01', 1000.00, 'Active'),
], columns=["policy_id", "customer_id", "policy_type", "start_date", "end_date", "premium_amount", "status"])

# Claims
claims = pd.DataFrame([
    (2001, 1001, '2023-05-10', 2500.00, 'Minor accident', 'Approved'),
    (2002, 1002, '2023-01-20', 10000.00, 'Water damage', 'Rejected'),
    (2003, 1003, '2023-04-01', 50000.00, 'Critical illness', 'Pending'),
    (2004, 1001, '2023-06-01', 1500.00, 'Theft of accessories', 'Approved'),
    (2005, 1005, '2023-05-15', 3000.00, 'Fender bender', 'Pending'),
    (2006, 1006, '2023-07-10', 25000.00, 'Fire damage', 'Approved'),
    (2007, 1007, '2023-08-05', 4000.00, 'Minor collision', 'Pending'),
    (2008, 1008, '2023-09-01', 2000.00, 'Routine checkup', 'Approved'),
    (2009, 1009, '2023-11-12', 150000.00, 'Major illness', 'Pending'),
    (2010, 1010, '2023-12-01', 5000.00, 'Storm damage', 'Rejected'),
], columns=["claim_id", "policy_id", "claim_date", "claim_amount", "claim_reason", "claim_status"])

# Vehicles
vehicles = pd.DataFrame([
    (4001, 1001, 'ABC1234', 'Toyota', 'Camry', 2020, 25000.00),
    (4002, 1005, 'DEF5678', 'Honda', 'Civic', 2022, 28000.00),
    (4003, 1007, 'GHI9012', 'Ford', 'Focus', 2019, 18000.00),
    (4004, 1001, 'JKL3456', 'Nissan', 'Rogue', 2021, 30000.00),
    (4005, 1005, 'MNO7890', 'BMW', 'X3', 2023, 55000.00),
    (4006, 1007, 'PQR1122', 'Mercedes', 'C-Class', 2020, 40000.00),
    (4007, 1001, 'STU3344', 'Subaru', 'Outback', 2018, 22000.00),
    (4008, 1005, 'VWX5566', 'Audi', 'A4', 2022, 48000.00),
    (4009, 1007, 'YZA7788', 'Volvo', 'XC60', 2021, 45000.00),
    (4010, 1001, 'BCD9900', 'Tesla', 'Model 3', 2023, 40000.00),
], columns=["vehicle_id", "policy_id", "registration_number", "make", "model", "year", "insured_value"])

# Payments
payments = pd.DataFrame([
    (3001, 1001, '2023-01-01', 1200.00, 'Card', 'Successful'),
    (3002, 1002, '2022-06-15', 800.00, 'Bank Transfer', 'Failed'),
    (3003, 1003, '2023-03-01', 500.00, 'Card', 'Successful'),
    (3004, 1004, '2023-02-01', 1500.00, 'UPI', 'Successful'),
    (3005, 1005, '2023-04-10', 1100.00, 'Bank Transfer', 'Successful'),
    (3006, 1006, '2023-05-01', 950.00, 'Card', 'Successful'),
    (3007, 1007, '2023-07-01', 1300.00, 'UPI', 'Successful'),
    (3008, 1008, '2023-08-01', 1600.00, 'Bank Transfer', 'Successful'),
    (3009, 1009, '2022-09-01', 600.00, 'Card', 'Successful'),
    (3010, 1010, '2023-10-01', 1000.00, 'UPI', 'Pending'),
], columns=["payment_id", "policy_id", "payment_date", "payment_amount", "payment_method", "payment_status"])

# Save to CSVs
customers.to_csv("data/customers.csv", index=False)
policies.to_csv("data/policies.csv", index=False)
claims.to_csv("data/claims.csv", index=False)
vehicles.to_csv("data/vehicles.csv", index=False)
payments.to_csv("data/payments.csv", index=False)

print("✔️ All CSVs written with pandas.")
