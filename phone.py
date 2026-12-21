"""Read an Egyptian phone number: who carries it, and where it is.

Two things people actually need from a number they did not type themselves:
is it a mobile or a landline, and which operator or governorate does it belong
to. A CRM full of 010-xxxx numbers and +20 numbers and 0020 numbers is the
everyday version of this problem.

    python phone.py 01012345678
    python phone.py "+20 100 123 4567" 0842345678 --json
"""

import argparse
import json
import re

# Mobile prefixes, after the leading 1. Source: Telephone numbers in Egypt
# (Wikipedia), checked 2026-12-21.
OPERATORS = {
    "10": "Vodafone",
    "11": "Etisalat",
    "12": "Orange",
    "15": "We",
}

# Landline area codes without the trunk 0. Source: same article, checked
# 2026-12-21. Cairo and Giza share 2; Alexandria is 3.
AREAS = {
    "2": "Cairo and Giza",
    "3": "Alexandria",
    "13": "Banha (Qalyubia)",
    "40": "Tanta (Gharbia)",
    "45": "Damanhour (Beheira)",
    "46": "Marsa Matruh",
    "47": "Kafr El Sheikh",
    "48": "Shebin El Kom (Monufia)",
    "50": "Mansoura (Dakahlia)",
    "55": "Zagazig (Sharqia)",
    "57": "Damietta",
    "62": "Suez",
    "64": "Ismailia",
    "65": "Hurghada (Red Sea)",
    "66": "Port Said",
    "69": "El Tor (South Sinai)",
    "82": "Beni Suef",
    "84": "Fayoum",
    "86": "Minya",
    "92": "Kharga (New Valley)",
    "93": "Sohag",
    "95": "Luxor",
    "96": "Qena",
}


def digits_only(text):
    """Keep the digits of a number, dropping spaces, dashes and brackets."""
    return re.sub(r"\D", "", text)


def to_national(text):
    """Reduce any Egyptian spelling of a number to its national form (0xxxxxxxxx).

    Accepts 01012345678, +20 10 1234 5678, 0020-10-1234-5678 and 201012345678.
    Raises ValueError when the result cannot be an Egyptian number.
    """
    raw = digits_only(text)
    if not raw:
        raise ValueError("no digits in {!r}".format(text))
    if raw.startswith("0020"):
        raw = raw[4:]
    elif raw.startswith("20") and len(raw) in (11, 12):
        raw = raw[2:]
    if not raw.startswith("0"):
        # an international number carries the national number without the
        # trunk zero: 20 100 123 4567 is 0100 123 4567 at home
        raw = "0" + raw
    return raw


def describe(text):
    """Work out what kind of Egyptian number this is.

    Returns a dict with kind, operator or area, the national form and E.164.
    """
    national = to_national(text)
    if len(national) == 11 and national[1] == "1":
        operator = OPERATORS.get(national[1:3])
        if operator is None:
            raise ValueError("unknown mobile prefix {!r}".format(national[:3]))
        return {
            "kind": "mobile",
            "operator": operator,
            "national": national,
            "e164": "+20" + national[1:],
        }
    if len(national) in (9, 10):
        for size in (2, 1):
            area = AREAS.get(national[1:1 + size])
            if area:
                return {
                    "kind": "landline",
                    "operator": None,
                    "area": area,
                    "national": national,
                    "e164": "+20" + national[1:],
                }
        raise ValueError("unknown landline area code in {!r}".format(national))
    raise ValueError("{!r} is not a valid Egyptian number length".format(national))


def main():
    parser = argparse.ArgumentParser(description="Read Egyptian phone numbers.")
    parser.add_argument("numbers", nargs="+", help="one or more numbers in any common spelling")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    args = parser.parse_args()

    results = []
    for text in args.numbers:
        try:
            results.append(describe(text))
        except ValueError as error:
            results.append({"input": text, "error": str(error)})

    if args.json:
        print(json.dumps(results, indent=2))
        return

    for result in results:
        if "error" in result:
            print("{:<24} {}".format(result["input"], result["error"]))
            continue
        if result["kind"] == "mobile":
            label = "{} mobile".format(result["operator"])
        else:
            label = "landline, {}".format(result["area"])
        print("{:<24} {:<26} {}  {}".format(result["national"], label, result["e164"], result["kind"]))


if __name__ == "__main__":
    main()
