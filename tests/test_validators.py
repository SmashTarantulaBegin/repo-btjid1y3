"""Comprehensive tests for the validators module."""

from src.validators import (
    is_strong_password,
    is_valid_credit_card,
    is_valid_date,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ip,
    is_valid_phone,
    is_valid_url,
    is_valid_username,
    validate_range,
)


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_email_with_dots(self):
        assert is_valid_email("first.last@example.com") is True

    def test_valid_email_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_invalid_email_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_email_no_domain(self):
        assert is_valid_email("user@") is False

    def test_invalid_email_no_tld(self):
        assert is_valid_email("user@example") is False

    def test_empty_string(self):
        assert is_valid_email("") is False


class TestIsValidUrl:
    def test_valid_http_url(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https_url(self):
        assert is_valid_url("https://example.com/path") is True

    def test_invalid_no_protocol(self):
        assert is_valid_url("example.com") is False

    def test_invalid_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty_string(self):
        assert is_valid_url("") is False


class TestIsValidIp:
    def test_valid_ip(self):
        assert is_valid_ip("192.168.1.1") is True

    def test_valid_ip_zeros(self):
        assert is_valid_ip("0.0.0.0") is True

    def test_valid_ip_max(self):
        assert is_valid_ip("255.255.255.255") is True

    def test_invalid_ip_too_high(self):
        assert is_valid_ip("256.1.1.1") is False

    def test_invalid_ip_too_few_octets(self):
        assert is_valid_ip("192.168.1") is False

    def test_invalid_ip_too_many_octets(self):
        assert is_valid_ip("192.168.1.1.1") is False

    def test_invalid_ip_letters(self):
        assert is_valid_ip("abc.def.ghi.jkl") is False

    def test_invalid_ip_leading_zeros(self):
        assert is_valid_ip("192.168.01.1") is False

    def test_invalid_ip_negative(self):
        assert is_valid_ip("192.168.-1.1") is False


class TestIsValidPhone:
    def test_valid_10_digit(self):
        assert is_valid_phone("5551234567") is True

    def test_valid_with_dashes(self):
        assert is_valid_phone("555-123-4567") is True

    def test_valid_with_parentheses(self):
        assert is_valid_phone("(555) 123-4567") is True

    def test_valid_with_country_code(self):
        assert is_valid_phone("+15551234567") is True

    def test_valid_with_country_code_no_plus(self):
        assert is_valid_phone("15551234567") is True

    def test_invalid_too_short(self):
        assert is_valid_phone("555123") is False

    def test_invalid_too_long(self):
        assert is_valid_phone("555123456789") is False


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("weak1pass!") is False

    def test_no_lowercase(self):
        assert is_strong_password("WEAK1PASS!") is False

    def test_no_digit(self):
        assert is_strong_password("WeakPass!") is False

    def test_no_special(self):
        assert is_strong_password("WeakPass1") is False

    def test_custom_min_length(self):
        assert is_strong_password("Ab1!", min_length=4) is True


class TestIsValidCreditCard:
    def test_valid_visa(self):
        assert is_valid_credit_card("4111111111111111") is True

    def test_valid_with_spaces(self):
        assert is_valid_credit_card("4111 1111 1111 1111") is True

    def test_valid_with_dashes(self):
        assert is_valid_credit_card("4111-1111-1111-1111") is True

    def test_invalid_number(self):
        assert is_valid_credit_card("1234567890123456") is False

    def test_too_short(self):
        assert is_valid_credit_card("411111") is False

    def test_non_numeric(self):
        assert is_valid_credit_card("abcdefghijklm") is False

    def test_too_long(self):
        assert is_valid_credit_card("41111111111111111111") is False


class TestIsValidDate:
    def test_valid_date(self):
        assert is_valid_date("2024-01-15") is True

    def test_valid_leap_year(self):
        assert is_valid_date("2024-02-29") is True

    def test_invalid_non_leap_year_feb29(self):
        assert is_valid_date("2023-02-29") is False

    def test_invalid_month_13(self):
        assert is_valid_date("2024-13-01") is False

    def test_invalid_month_0(self):
        assert is_valid_date("2024-00-01") is False

    def test_invalid_day_32(self):
        assert is_valid_date("2024-01-32") is False

    def test_invalid_day_0(self):
        assert is_valid_date("2024-01-00") is False

    def test_invalid_format(self):
        assert is_valid_date("01/15/2024") is False

    def test_unsupported_format(self):
        assert is_valid_date("15-01-2024", fmt="DD-MM-YYYY") is False

    def test_century_leap_year(self):
        assert is_valid_date("2000-02-29") is True

    def test_century_non_leap_year(self):
        assert is_valid_date("1900-02-29") is False


class TestValidateRange:
    def test_within_range(self):
        assert validate_range(5, min_val=1, max_val=10) is True

    def test_below_min(self):
        assert validate_range(0, min_val=1, max_val=10) is False

    def test_above_max(self):
        assert validate_range(11, min_val=1, max_val=10) is False

    def test_no_min(self):
        assert validate_range(5, max_val=10) is True

    def test_no_max(self):
        assert validate_range(5, min_val=1) is True

    def test_no_bounds(self):
        assert validate_range(999) is True

    def test_at_boundary(self):
        assert validate_range(10, min_val=1, max_val=10) is True


class TestIsValidHexColor:
    def test_valid_6_digit(self):
        assert is_valid_hex_color("#FF5733") is True

    def test_valid_3_digit(self):
        assert is_valid_hex_color("#F00") is True

    def test_valid_lowercase(self):
        assert is_valid_hex_color("#ff5733") is True

    def test_invalid_no_hash(self):
        assert is_valid_hex_color("FF5733") is False

    def test_invalid_wrong_length(self):
        assert is_valid_hex_color("#FF57") is False

    def test_invalid_characters(self):
        assert is_valid_hex_color("#GGGGGG") is False


class TestIsValidUsername:
    def test_valid_username(self):
        assert is_valid_username("user_name") is True

    def test_valid_with_hyphen(self):
        assert is_valid_username("user-name") is True

    def test_valid_alphanumeric(self):
        assert is_valid_username("user123") is True

    def test_too_short(self):
        assert is_valid_username("ab") is False

    def test_too_long(self):
        assert is_valid_username("a" * 21) is False

    def test_invalid_characters(self):
        assert is_valid_username("user@name") is False

    def test_custom_lengths(self):
        assert is_valid_username("ab", min_length=2, max_length=5) is True
