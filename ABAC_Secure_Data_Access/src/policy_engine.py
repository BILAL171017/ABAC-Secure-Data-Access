
# ABAC Policy Decision Point (PDP)

import json
import os

# Load policies from configuration file

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

POLICY_FILE = os.path.join(
    BASE_DIR, "config", "policies.json"
)

with open(POLICY_FILE, "r") as file:
    POLICIES = json.load(file)


def evaluate_access(user, resource, action, environment):

    # Check user and resource
    if not user:
        return "DENY", "Unknown user"

    if not resource:
        return "DENY", "Unknown resource"

    # Environment-based security
    allowed_time = POLICIES["environment"]["allowed_time"]
    allowed_location = POLICIES["environment"]["allowed_location"]

    if environment.get("time") != allowed_time:
        return "DENY", "Outside business hours"

    if environment.get("location") != allowed_location:
        return "DENY", "Untrusted location"

    # Tenant isolation
    if user["tenant_id"] != resource["owner_tenant"]:
        return "DENY", "Tenant mismatch"

    # Clearance levels
    clearance_levels = POLICIES["clearance_levels"]

    user_level = clearance_levels.get(user["clearance"], 0)

    resource_level = clearance_levels.get(
        resource["sensitivity"], 99
    )

    if user_level < resource_level:
        return "DENY", "Insufficient clearance"

    # Check action permissions from JSON
    allowed_clearances = POLICIES["actions"].get(action, [])

    if user["clearance"] not in allowed_clearances:
        return "DENY", "Action not permitted"

    return "ALLOW", action.capitalize() + " permission granted"
