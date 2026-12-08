# ABAC Attribute Definitions

users = {
    "admin": {
        "user_id": "U001",
        "department": "IT",
        "tenant_id": "A",
        "clearance": "high"
    },

    "analyst": {
        "user_id": "U002",
        "department": "Analytics",
        "tenant_id": "A",
        "clearance": "medium"
    },

    "partner": {
        "user_id": "U003",
        "department": "External",
        "tenant_id": "B",
        "clearance": "low"
    }
}


resources = {
    "sales": {
        "owner_tenant": "A",
        "sensitivity": "medium"
    },

    "employees": {
        "owner_tenant": "A",
        "sensitivity": "high"
    },

    "analytics": {
        "owner_tenant": "B",
        "sensitivity": "low"
    }
}
