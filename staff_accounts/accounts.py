import copy

DEMO_STAFF = {
    "id": "staff-001",
    "name": "Demo Staff",
    "role": "floor staff",
    "shop": {"id": "shop-001", "name": "Demo Running Shop"},
}


def get_current_staff() -> dict:
    return copy.deepcopy(DEMO_STAFF)