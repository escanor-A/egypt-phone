"""Tests for the number parsing. No network needed.

    python -m unittest -v test_phone
"""

import unittest

from phone import describe, digits_only, to_national


class NormaliseTests(unittest.TestCase):
    def test_spaces_and_dashes_go(self):
        self.assertEqual(digits_only("010-1234 5678"), "01012345678")

    def test_local_number_is_unchanged(self):
        self.assertEqual(to_national("01012345678"), "01012345678")

    def test_plus_20(self):
        self.assertEqual(to_national("+20 10 1234 5678"), "01012345678")

    def test_double_zero_20(self):
        self.assertEqual(to_national("0020-10-1234-5678"), "01012345678")

    def test_bare_20(self):
        self.assertEqual(to_national("201012345678"), "01012345678")

    def test_nothing_numeric(self):
        with self.assertRaises(ValueError):
            to_national("hello")

    def test_a_number_without_the_trunk_zero_gains_one(self):
        self.assertEqual(to_national("1001234567"), "01001234567")

    def test_a_number_that_is_too_short_is_rejected(self):
        with self.assertRaises(ValueError):
            describe("12345")


class DescribeTests(unittest.TestCase):
    def test_vodafone(self):
        self.assertEqual(describe("01012345678")["operator"], "Vodafone")

    def test_orange(self):
        self.assertEqual(describe("01212345678")["operator"], "Orange")

    def test_we(self):
        self.assertEqual(describe("01512345678")["operator"], "We")

    def test_etisalat(self):
        self.assertEqual(describe("01112345678")["operator"], "Etisalat")

    def test_unknown_mobile_prefix(self):
        with self.assertRaises(ValueError):
            describe("01912345678")

    def test_e164_is_plus_20_without_the_trunk_zero(self):
        self.assertEqual(describe("01012345678")["e164"], "+201012345678")

    def test_fayoum_landline(self):
        result = describe("0842345678")
        self.assertEqual(result["kind"], "landline")
        self.assertIn("Fayoum", result["area"])

    def test_cairo_landline(self):
        result = describe("0223456789")
        self.assertEqual(result["area"], "Cairo and Giza")

    def test_alexandria_landline(self):
        self.assertEqual(describe("034567890")["area"], "Alexandria")

    def test_wrong_length(self):
        with self.assertRaises(ValueError):
            describe("0101234")


if __name__ == "__main__":
    unittest.main()
