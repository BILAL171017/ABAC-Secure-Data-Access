
# Secure Data Access Controller

import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from src.attributes import users, resources
from src.policy_engine import evaluate_access
from src.audit_logger import log_access
from data.database import get_table


def access_data(username, resource_name, action):

    user = users.get(username)
    resource = resources.get(resource_name)

    environment = {
        "time": "business_hours",
        "location": "office"
    }

    decision, reason = evaluate_access(
        user,
        resource,
        action,
        environment
    )

    if decision == "ALLOW":
        data = get_table(resource_name)

        data = [
            row for row in data
            if row["tenant"] == user["tenant_id"]
        ]

    else:
        data = []

    log_access(
        username,
        resource_name,
        action,
        decision,
        reason
    )

    return decision, data, reason
