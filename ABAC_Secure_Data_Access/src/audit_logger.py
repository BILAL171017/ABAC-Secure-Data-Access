# ABAC Audit Logger

import logging
import os

LOG_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "logs",
    "access.log"
)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(message)s"
)


def log_access(user, resource, action, decision, reason):

    logging.info(
        "User: %s | Resource: %s | Action: %s | "
        "Decision: %s | Reason: %s",
        user,
        resource,
        action,
        decision,
        reason
    )
