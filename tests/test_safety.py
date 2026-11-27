import pytest

from safety import check_input, check_output

ALLOWED = [{"id": "P001"}]


@pytest.mark.parametrize("notes", ["my knee hurts", "Has PLANTAR FASCIITIS", "shin splints lately"])
def test_check_input_flags_injury(notes):
    result = check_input(notes)
    assert result["ok"] is False
    assert "injury" in result["flags"]


def test_check_input_allows_normal_notes():
    assert check_input("soft road shoes, size 9, budget 120")["ok"] is True


def test_check_input_does_not_match_inside_other_words():
    assert check_input("running holiday in Spain, size 9")["ok"] is True


def test_check_input_flags_phone_number():
    assert "personal_details" in check_input("call her on 087 123 4567, size 8")["flags"]


def test_check_input_flags_empty_notes():
    assert check_input("   ")["flags"] == ["empty"]


def test_check_output_keeps_valid_item():
    item = {"product_id": "P001", "reason": "Soft foam", "trade_off": "Heavier"}
    result = check_output([item], ALLOWED)
    assert result["ok"] is True
    assert result["shortlist"] == [item]


def test_check_output_removes_invented_product():
    item = {"product_id": "P999", "reason": "x", "trade_off": "y"}
    result = check_output([item], ALLOWED)
    assert result["flags"] == ["unknown_product"]
    assert result["shortlist"] == []


def test_check_output_blocks_medical_claim():
    item = {"product_id": "P001", "reason": "Corrects overpronation", "trade_off": "None"}
    assert check_output([item], ALLOWED)["flags"] == ["medical_claim"]


def test_check_output_removes_item_missing_trade_off():
    item = {"product_id": "P001", "reason": "Soft foam"}
    assert check_output([item], ALLOWED)["flags"] == ["incomplete"]