"""Hindi Number Converter - convert between English digits, Devanagari digits
and Hindi number words (up to crore).

Stdlib only. Uses the Indian numbering system: lakh (1,00,000) and crore (1,00,00,000).
Run:  python3 hindi_number_converter.py --to-devanagari 2026
       python3 hindi_number_converter.py --to-words 2026
       python3 hindi_number_converter.py --from-devanagari २०२६
"""
import argparse
import sys

DEVANAGARI = "०१२३४५६७८९"
ENGLISH = "0123456789"
ONES = ["", "ek", "do", "teen", "chaar", "paanch", "chhah", "saat", "aath", "nau"]
TEENS = ["das", "gyaarah", "baarah", "terah", "chaudah", "pandrah", "solah",
         "satrah", "attharah", "unnees"]
TENS = ["", "", "bees", "tees", "chaalees", "pachaas", "saath", "sattar",
        "assi", "nabbe"]


def to_devanagari(n):
    return "".join(DEVANAGARI[int(ch)] for ch in str(n))


def from_devanagari(s):
    out = []
    for ch in s.strip():
        if ch not in DEVANAGARI:
            raise ValueError(f"Not a Devanagari digit: {ch!r}")
        out.append(ENGLISH[DEVANAGARI.index(ch)])
    return int("".join(out))


def _under_100(n):
    if n < 10:
        return ONES[n]
    if n < 20:
        return TEENS[n - 10]
    tens, ones = divmod(n, 10)
    return TENS[tens] + (" " + ONES[ones] if ones else "")


def _under_1000(n):
    hundreds, rest = divmod(n, 100)
    parts = []
    if hundreds:
        parts.append(ONES[hundreds] + " sau")
    if rest:
        parts.append(_under_100(rest))
    return " ".join(parts)


def to_words(n):
    if n == 0:
        return "shunya"
    if n < 0:
        return "rin " + to_words(-n)
    parts = []
    crore, n = divmod(n, 10_000_000)
    if crore:
        parts.append(_under_100(crore) + " crore")
    lakh, n = divmod(n, 100_000)
    if lakh:
        parts.append(_under_100(lakh) + " lakh")
    thousand, n = divmod(n, 1000)
    if thousand:
        parts.append(_under_100(thousand) + " hazaar")
    if n:
        parts.append(_under_1000(n))
    return " ".join(parts)


def main(argv=None):
    p = argparse.ArgumentParser(description="Hindi Number Converter")
    p.add_argument("--to-devanagari", type=int, help="Convert a number to Devanagari digits")
    p.add_argument("--from-devanagari", help="Convert Devanagari digits to a number")
    p.add_argument("--to-words", type=int, help="Convert a number to Hindi words")
    args = p.parse_args(argv)
    try:
        if args.to_devanagari is not None:
            print(f"{args.to_devanagari} -> {to_devanagari(args.to_devanagari)}")
        elif args.from_devanagari:
            print(f"{args.from_devanagari} -> {from_devanagari(args.from_devanagari)}")
        elif args.to_words is not None:
            print(f"{args.to_words} -> {to_words(args.to_words)}")
        else:
            p.print_help()
            return 1
    except ValueError as e:
        print(f"Error: {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
