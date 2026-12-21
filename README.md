# egypt-phone

Read an Egyptian phone number: mobile or landline, which operator, which governorate, and the number in one standard form.

```bash
python phone.py 01012345678 "+20 100 123 4567" 0842345678 01912345678
```

```
01012345678              Vodafone mobile            +201012345678  mobile
01001234567              Vodafone mobile            +201001234567  mobile
0842345678               landline, Fayoum           +20842345678  landline
01912345678              unknown mobile prefix '019'
```

## The problem

Egyptian numbers arrive in every spelling: `01012345678`, `010 1234 5678`, `+20 10 1234 5678`, `0020-10-1234-5678`, sometimes without the leading zero. In a spreadsheet or a customer database that is the same person five times, and deduplicating them by hand is slow and error-prone. Call centres have a second version of the problem: they want to know which operator a mobile belongs to before they dial, because the prefix decides which network it lands on.

This tool turns any of those spellings into one national form, one international form, and the fact behind the prefix.

## What it does

- Strips spaces, dashes and brackets, and accepts the `0`, `+20`, `0020` and bare `20` spellings.
- Recognises a mobile by its 11-digit shape and names the operator from the prefix.
- Recognises a landline by its 9 or 10-digit shape and names the area from its code.
- Refuses a number it cannot classify, with the reason, instead of guessing.
- Takes as many numbers as you give it, and `--json` for use from another program.

## Where the prefixes come from

The operator and area tables are in `phone.py` with their source named above them: the **Telephone numbers in Egypt** article on Wikipedia, checked on **2026-12-21**.

| Mobile prefix | Operator |
|---|---|
| 010 | Vodafone |
| 011 | Etisalat |
| 012 | Orange |
| 015 | We |

Landlines: `02` Cairo and Giza, `03` Alexandria, and the governorate codes 13, 40, 45, 46, 47, 48, 50, 55, 57, 62, 64, 65, 66, 69, 82, 84, 86, 92, 93, 95, 96.

Number portability exists in Egypt, so a mobile prefix is the network the number was issued on, not proof of the operator today. The tool reports the prefix, and the README says so.

## What this is not

- **Not a lookup of the owner.** It reads the number's structure; it knows nothing about who holds it.
- **Not a validation of existence.** A number can fit every rule here and still not be in service.
- **Not a complete numbering plan.** Short codes, hotlines (15xxx, 16xxx, 17xxx, 19xxx), toll-free 0800 and premium 09xx numbers are out of scope, and the tool says "not a valid Egyptian number length" rather than pretending.

## Run it

Python 3.8 or newer, no packages, no network.

```bash
git clone https://github.com/escanor-A/egypt-phone.git
cd egypt-phone
python phone.py 01012345678
python phone.py 0842345678 034567890 --json
```

## Tests

```bash
python -m unittest -v test_phone
```

The tests cover the five spellings of one number, all four mobile operators, an unknown mobile prefix, a Cairo, Alexandria and Fayoum landline, a number that is too short, and text with no digits. They need no network.

## Layout

```
phone.py        the prefix tables, the normaliser, the classifier
test_phone.py   unit tests for both
```

## Licence

MIT.
