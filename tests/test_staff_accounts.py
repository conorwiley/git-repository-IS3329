from staff_accounts import get_current_staff


def test_demo_staff_belongs_to_demo_shop():
    assert get_current_staff()["shop"]["id"] == "shop-001"


def test_changing_result_does_not_change_demo_staff():
    staff = get_current_staff()
    staff["shop"]["id"] = "hacked"
    assert get_current_staff()["shop"]["id"] == "shop-001"