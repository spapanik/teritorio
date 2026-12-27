import pytest

import teritorio


def test_iso_codes_resolve_to_the_same_language() -> None:
    assert "Languages" in teritorio.__all__
    languages = teritorio.Languages()
    german = languages.DEU
    assert german is languages["de"] is languages["deu"] is languages["ger"]
    assert german is languages.DE is languages.GER
    assert german.english_name == "German"
    assert german.iso_639_1 == "de"
    assert german.iso_639_2b == "ger"
    assert german.iso_639_2t == german.iso_639_3 == "deu"


def test_codes_not_in_all_three_parts() -> None:
    languages = teritorio.Languages()
    assert languages.CMN.english_name == "Mandarin Chinese"
    assert languages.CMN.iso_639_3 == "cmn"
    assert languages.CMN.iso_639_1 is None
    assert languages.CMN.iso_639_2b is None
    assert languages.CMN.iso_639_2t is None
    assert languages.GEM.english_name == "Germanic languages"
    assert languages.GEM.iso_639_2b == languages.GEM.iso_639_2t == "gem"
    assert languages.GEM.iso_639_3 is None


def test_languages_iterate_once_per_entry() -> None:
    languages = teritorio.Languages()
    assert languages is teritorio.Languages()
    assert len(languages) == len(set(languages)) == 7994
    assert sum(lang.iso_639_1 is not None for lang in languages) == 183
    assert sum(lang.iso_639_2b is not None for lang in languages) == 486
    assert sum(lang.iso_639_2t is not None for lang in languages) == 486
    assert sum(lang.iso_639_3 is not None for lang in languages) == 7928
    assert languages["ENG"] is languages["en"] is languages["eNg"]
    assert languages["hbs"].iso_639_1 is None


def test_all_codes_round_trip() -> None:
    languages = teritorio.Languages()
    for language in languages:
        for code in (
            language.iso_639_1,
            language.iso_639_2b,
            language.iso_639_2t,
            language.iso_639_3,
        ):
            if code is not None:
                assert languages[code] is getattr(languages, code.upper()) is language


@pytest.mark.parametrize("code", ["qaa", "qtz", "sh", "mol", "en-US", "ß"])
def test_unassigned_or_deprecated_code(code: str) -> None:
    languages = teritorio.Languages()
    with pytest.raises(KeyError):
        languages[code]
