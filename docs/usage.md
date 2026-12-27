# Usage

Import `Countries`, `Currencies` and `Languages` from `teritorio`. Each
collection is an iterable singleton that loads its data on first use.
Each entry is a frozen dataclass.

## Countries

`Countries` is an iterable of all countries

Example usage of the `Countries` class.

```python
from teritorio import Countries

# list all countries
for country in Countries():
    print(country)

# get a specific country
countries = Countries()

# access the country as an attribute
print(countries.DEU)
# prints Country(english_name='Germany', french_name="Allemagne (l')", alpha_2_code='DE', alpha_3_code='DEU', numeric_code=276)

# access the country with square brackets
print(countries["DEU"])
# prints Country(english_name='Germany', french_name="Allemagne (l')", alpha_2_code='DE', alpha_3_code='DEU', numeric_code=276)
```

## Currencies

`Currencies` is an iterable of all currencies

Example usage of the `Currencies` class.

```python
from teritorio import Currencies

# list all currencies
for currency in Currencies():
    print(currency)

# get a specific currency
currencies = Currencies()

# access the currency as an attribute
print(currencies.GBP)
# print Currency(code='GBP', name='Pound Sterling', entities=('GUERNSEY', 'ISLE OF MAN', 'JERSEY', 'UNITED KINGDOM OF GREAT BRITAIN AND NORTHERN IRELAND (THE)'), numeric_code=826, minor_units=2)

# access the currency with square brackets
print(currencies["GBP"])
# prints Currency(code='GBP', name='Pound Sterling', entities=('GUERNSEY', 'ISLE OF MAN', 'JERSEY', 'UNITED KINGDOM OF GREAT BRITAIN AND NORTHERN IRELAND (THE)'), numeric_code=826, minor_units=2)
```

## Languages

Look up a language by any of its ISO 639 codes. Attribute names are uppercase.
Square brackets accept either case. Iteration yields each entry once even when
several codes refer to it.

```python
from teritorio import Languages

languages = Languages()
german = languages.DEU
assert german is languages["de"] is languages["ger"]
assert german.english_name == "German"
assert german.iso_639_1 == "de"
assert german.iso_639_2b == "ger"  # bibliographic
assert german.iso_639_2t == "deu"  # terminology
assert german.iso_639_3 == "deu"
```

When a language has no code in one of the standards, that field is `None`.
For example, Mandarin Chinese (`cmn`) has only a Part 3 code. The collection
of Germanic languages (`gem`) has a Part 2 code and no Part 3 code.
Private-use ranges and withdrawn codes are excluded. An unknown code
raises `KeyError` with square brackets or `AttributeError` with a dot.

### Updating the language data

The package works offline. To refresh the bundled data and type hints, download
the [Library of Congress UTF-8 list](https://www.loc.gov/standards/iso639-2/ascii_8bits.html)
and the [IANA Language Subtag Registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry).
Run the following command from the repository root.

```sh
python dev_scripts/update_language.py --definitions ISO-639-2_utf-8.txt --registry language-subtag-registry
```

The Library of Congress supplies the Part 1 and Part 2 mappings. The generator
uses the first IANA description as the English name and the active language
subtags to identify Part 3 entries, excluding collections and private use.
It maps the IANA subtag `sh` to `hbs` without reinstating the withdrawn Part 1 code.
