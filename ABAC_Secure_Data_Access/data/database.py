# Sample Analytics Database

database = {
    "sales": [
        {"id": 1, "tenant": "A", "product": "Laptop", "revenue": 50000},
        {"id": 2, "tenant": "B", "product": "Mobile", "revenue": 20000},
        {"id": 3, "tenant": "A", "product": "Tablet", "revenue": 15000}
    ],

    "employees": [
        {"id": 1, "tenant": "A", "name": "Rahul", "salary": 40000},
        {"id": 2, "tenant": "B", "name": "Priya", "salary": 45000}
    ],

    "analytics": [
        {"id": 1, "tenant": "A", "report": "Monthly Sales"},
        {"id": 2, "tenant": "B", "report": "Customer Growth"}
    ]
}


def get_table(table_name):
    return database.get(table_name, [])
