import pytest

from catalogue import find_products

SHOP = {"id": "shop-001"}


@pytest.fixture
def catalogue():
    return {
        "shop": {"id": "shop-001"},
        "products": [
            {"id": "A", "price": 100, "width": "standard", "stock": {"9": 2, "10": 0}},
            {"id": "B", "price": 160, "width": "standard", "stock": {"9": 1}},
            {"id": "C", "price": 90, "width": "wide", "stock": {"9": 3}},
        ],
    }


def ids(products):
    return [p["id"] for p in products]


def test_excludes_sizes_out_of_stock(catalogue):
    assert ids(find_products({"size": "10"}, SHOP, catalogue)) == []


def test_filters_by_budget(catalogue):
    assert ids(find_products({"size": "9", "budget": 120}, SHOP, catalogue)) == ["A", "C"]


def test_filters_by_width(catalogue):
    assert ids(find_products({"size": "9", "width": "wide"}, SHOP, catalogue)) == ["C"]


def test_accepts_size_as_number(catalogue):
    assert ids(find_products({"size": 9}, SHOP, catalogue)) == ["A", "B", "C"]


def test_no_match_when_nothing_fits(catalogue):
    assert find_products({"size": "9", "budget": 50}, SHOP, catalogue) == []


def test_other_shop_sees_nothing(catalogue):
    assert find_products({"size": "9"}, {"id": "shop-999"}, catalogue) == []


def test_real_catalogue_file_loads():
    assert len(find_products({}, SHOP)) >= 10