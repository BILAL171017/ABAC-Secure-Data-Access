
# ABAC Secure Data Access Layer

## Project Overview
This project implements Attribute-Based Access Control (ABAC) for a multi-tenant analytics platform.

It controls access to data based on user attributes, resource attributes, actions, and environmental conditions.

## Objectives
- Implement attribute-based access control.
- Enforce tenant-level data isolation.
- Apply clearance-based access restrictions.
- Support read and write permissions.
- Record access decisions using audit logs.
- Provide a command-line security dashboard.

## Technologies Used
- Python 3.11
- JSON
- Python Logging Module

## Project Structure
```text
ABAC_Secure_Data_Access/
├── main.py
├── config/
│   └── policies.json
├── data/
│   ├── __init__.py
│   └── database.py
├── logs/
│   └── access.log
└── src/
    ├── __init__.py
    ├── attributes.py
    ├── policy_engine.py
    ├── audit_logger.py
    └── access_controller.py
```

## Access Control Features
1. User attribute verification.
2. Resource sensitivity verification.
3. Tenant isolation.
4. Environment-based restrictions.
5. Read and write permission checks.
6. Allow or deny decisions.
7. Audit logging.

## How to Run
1. Install Python 3.11 or later.
2. Open the project folder.
3. Run `main.py` using Python IDLE or a terminal.

## Sample Users
- Admin: High clearance, Tenant A.
- Analyst: Medium clearance, Tenant A.
- Partner: Low clearance, Tenant B.

## Expected Results
The system grants or denies access according to configured ABAC policies and records each decision in `logs/access.log`.
