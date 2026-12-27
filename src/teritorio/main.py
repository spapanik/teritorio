from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Generic, TypeVar

from pyutilkit.classes import Singleton

_T = TypeVar("_T")


class DataListIterator(Generic[_T]):
    def __init__(self, data: dict[str, _T]) -> None:
        self.values = (data[key] for key in sorted(data))

    def __iter__(self) -> DataListIterator[_T]:
        return self

    def __next__(self) -> _T:
        return next(self.values)


class DataList(Generic[_T]):
    _data_path: Path
    _object_class: type[_T]

    def __init__(self) -> None:
        with self._data_path.open() as file:
            data = json.load(file, object_hook=_list_to_tuple)

        self._data: dict[str, _T] = {}
        for key, raw_obj in data.items():
            obj = self._object_class(**raw_obj)
            self._data[key] = obj
            setattr(self, key, obj)

    def __str__(self) -> str:
        return f"{self.__class__.__name__}()"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"

    def __len__(self) -> int:
        return len(self._data)

    def __getitem__(self, key: str) -> _T:
        return self._data[key]

    def __iter__(self) -> DataListIterator[_T]:
        return DataListIterator(self._data)


@dataclass(frozen=True, order=True)
class Country:
    english_name: str
    french_name: str
    alpha_2_code: str
    alpha_3_code: str
    numeric_code: int


class Countries(DataList[Country], metaclass=Singleton):
    _data_path = Path(__file__).parent.joinpath("_data/country.json")
    _object_class = Country


@dataclass(frozen=True, order=True)
class Currency:
    code: str
    name: str
    entities: tuple[str, ...]
    numeric_code: int
    minor_units: int | None


class Currencies(DataList[Currency], metaclass=Singleton):
    _data_path = Path(__file__).parent.joinpath("_data/currency.json")
    _object_class = Currency


@dataclass(frozen=True, order=True)
class Language:
    english_name: str
    iso_639_1: str | None = None
    iso_639_2b: str | None = None
    iso_639_2t: str | None = None
    iso_639_3: str | None = None


class Languages(DataList[Language], metaclass=Singleton):
    _data_path = Path(__file__).parent.joinpath("_data/language.json")
    _object_class = Language

    def __init__(self) -> None:
        super().__init__()
        # Keep aliases out of _data so iteration counts each entry once.
        self._aliases: dict[str, str] = {}
        for key, language in self._data.items():
            for code in (language.iso_639_1, language.iso_639_2b):
                if code is not None and code.upper() != key:
                    self._aliases[code.upper()] = key
                    setattr(self, code.upper(), language)

    def __getitem__(self, key: str) -> Language:
        code = key.upper() if key.isascii() else key
        return self._data[self._aliases.get(code, code)]


def _list_to_tuple(obj: object) -> object:
    if isinstance(obj, list):
        return tuple(obj)
    if isinstance(obj, dict):
        return {key: _list_to_tuple(value) for key, value in obj.items()}
    return obj
