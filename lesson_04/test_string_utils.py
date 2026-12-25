import pytest
from string_utils import StringUtils

string_utils = StringUtils()


@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected_res", [
    ("hello", "Hello"),
    ("love skypro", "Love skypro"),
    ("test 123", "Test 123"),
    ("Python", "Python")
])
def test_capitalize_positive(input_str, expected_res):
    assert string_utils.capitalize(input_str) == expected_res


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected_res", [
    ("", ""),
    ("   ", "   "),
    ("123", "123")
])
def test_capitalize_negative(input_str, expected_res):
    assert string_utils.capitalize(input_str) == expected_res


@pytest.mark.negative
@pytest.mark.parametrize("input_inv, expected_res", [(None, AttributeError)])
def test_capitalize_negative_invalid(input_inv, expected_res):
    with pytest.raises(expected_res):
        string_utils.capitalize(input_inv)


@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected_res", [
    (" hello", "hello"),
    ("   Skypro", "Skypro"),
    (" test 123", "test 123"),
    ("             Python", "Python"),
    (" ", "")
])
def test_trim_positive(input_str, expected_res):
    assert string_utils.trim(input_str) == expected_res


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected_res", [
    ("hello", "hello"),
    ("Skypro   ", "Skypro   "),
    ("test     123", "test     123"),
    (".", "."),
    ("", "")
])
def test_trim_negative(input_str, expected_res):
    assert string_utils.trim(input_str) == expected_res


@pytest.mark.positive
@pytest.mark.parametrize("input_str, symbol, expected_res", [
    ("Hello", "o", True),
    ("Skypro", "S", True),
    ("Skypro", "Sky", True),
    ("Python", "D", False),
    ("lesson", " ", False),
    ("skypro", "S", False)
])
def test_contains_positive(input_str, symbol, expected_res):
    assert string_utils.contains(input_str, symbol) == expected_res


@pytest.mark.negative
@pytest.mark.parametrize("input_str, symbol, expected_res", [
    ("hello", "", True),
    ("Test 123", " ", True),
    ("skypro", "1", False),
    (" ", "", True),
    (" ", "d", False),
    ("", " ", False),
    ("", "s", False),
    ("", "", True)
])
def test_contains_negative(input_str, symbol, expected_res):
    assert string_utils.contains(input_str, symbol) == expected_res


@pytest.mark.positive
@pytest.mark.parametrize("input_str, symbol, expected_res", [
    ("Hello", "llo", "He"),
    ("Skypro", "S", "kypro"),
    ("test 123", " ", "test123"),
    ("lesson", "lesson", ""),
    ("sky-pro", "-", "skypro")
])
def test_delete_symbol_positive(input_str, symbol, expected_res):
    assert string_utils.delete_symbol(input_str, symbol) == expected_res


@pytest.mark.negative
@pytest.mark.parametrize("input_str, symbol, expected_res", [
    ("Hello", "", "Hello"),
    ("Skypro", "world", "Skypro"),
    (" ", "", " "),
    ("lesson", "d", "lesson"),
    ("Skypro", "*", "Skypro"),
    ("", "s", "")
])
def test_delete_symbol_negative(input_str, symbol, expected_res):
    assert string_utils.delete_symbol(input_str, symbol) == expected_res
