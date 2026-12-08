
# ABAC Secure Data Access - CLI Dashboard

import os

from src.access_controller import access_data
from src.attributes import users, resources


def display_security_summary():

    log_file = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "logs",
        "access.log"
    )

    allowed = 0
    denied = 0

    if os.path.exists(log_file):
        with open(log_file, "r") as file:
            for line in file:
                if "Decision: ALLOW" in line:
                    allowed += 1
                elif "Decision: DENY" in line:
                    denied += 1

    print("\n========== SECURITY SUMMARY ==========")
    print("Allowed Requests:", allowed)
    print("Denied Requests:", denied)
    print("Total Requests:", allowed + denied)
    print("======================================")


def display_dashboard():

    while True:

        print("\n====================================")
        print("   SECURE DATA ACCESS DASHBOARD")
        print("====================================")

        print("\nAvailable Users:")
        for username in users:
            print("-", username)

        print("\nAvailable Data Tables:")
        for table in resources:
            print("-", table)

        print("\nAvailable Actions:")
        print("- read")
        print("- write")

        username = input("\nEnter username: ").lower()
        resource = input("Enter data table: ").lower()
        action = input("Enter action: ").lower()

        decision, data, reason = access_data(
            username,
            resource,
            action
        )

        print("\n========== ACCESS RESULT ==========")
        print("Decision:", decision)
        print("Reason:", reason)

        if decision == "ALLOW":
            print("\nRetrieved Data:")
            for row in data:
                print(row)
        else:
            print("\nAccess denied. Data cannot be displayed.")

        print("\n==================================")

        display_security_summary()

        choice = input(
            "\nDo you want to continue? (yes/no): "
        ).lower()

        if choice != "yes":
            print("\nThank you for using ABAC Dashboard!")
            break


if __name__ == "__main__":
    display_dashboard()
