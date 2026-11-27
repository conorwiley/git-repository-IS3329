import pytest

from needs_extraction import NeedsExtractor, extract_needs, get_extractor


def test_extracts_every_field():
    profile = extract_needs("wide trail shoes, soft, for a marathon, size 10.5, budget €130")
    assert profile == {"size": "10.5", "budget": 130, "width": "wide",
                       "surface": "trail", "cushioning": "soft", "use": "long runs"}


def test_missing_details_are_none():
    profile = extract_needs("comfy shoes please")
    assert all(value is None for value in profile.values())


def test_always_returns_the_same_keys():
    assert set(extract_needs("anything").keys()) == {"size", "budget", "width",
                                                     "surface", "cushioning", "use"}


def test_get_extractor_returns_the_interface():
    assert isinstance(get_extractor(), NeedsExtractor)


def test_interface_cannot_be_used_directly():
    with pytest.raises(TypeError):
        NeedsExtractor()