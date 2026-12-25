"""Normalize Persian text so spelling variants match in a keyword search.

Background: https://datacheck.ir/blog/persian-sentiment-analysis
"""
import re

# Arabic yeh, alef maksura and kaf to their Persian forms.
# Tatweel and the zero-width (half-space) characters are removed.
_CHARS = str.maketrans({
    "\u064a": "\u06cc",
    "\u0649": "\u06cc",
    "\u0643": "\u06a9",
    "\u0640": None,
    "\u200c": None,
    "\u200d": None,
})


def normalize(text):
    return re.sub(r"\s+", " ", text.translate(_CHARS)).strip()


def contains(text, keyword):
    """True if keyword appears in text after both are normalized."""
    return normalize(keyword) in normalize(text)


if __name__ == "__main__":
    print(normalize("قیمت\u200cها") == normalize("قيمتها"))
    print(contains("كيفيت  محصول خوب بود", "کیفیت محصول"))
