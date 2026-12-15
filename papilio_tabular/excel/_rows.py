from collections.abc import Callable, Generator, Iterator
from dataclasses import dataclass
from operator import itemgetter
from typing import TypeVar, cast

from openpyxl.utils.cell import get_column_letter
from pydantic import TypeAdapter, ValidationError

from ._errors import HeaderExc, RowExc, RowIssue

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class ReadColumn:
    field: str
    title: str
    required: bool


def decode_rows(
    rows: Iterator[tuple[object, ...]],
    columns: tuple[ReadColumn, ...],
    adapter: TypeAdapter[T],
    name: str,
    header: int,
    issues: list[RowIssue] | None,
) -> Generator[T]:
    first = next(rows, ())
    indexes = _header_indexes(first, columns, name, header)
    keys = tuple(indexes)
    members = indexes.values()
    positions = tuple(members)
    width = max(positions) + 1
    select = _select_values(positions)
    validate = adapter.validate_python

    for row_number, raw in enumerate(rows, start=header + 1):
        if not raw:
            continue
        if len(raw) < width:
            raw += (None,) * (width - len(raw))
        values = select(raw)
        if all(value is None for value in values):
            continue
        try:
            pairs = zip(keys, values)
            fields = dict(pairs)
            record = validate(fields, by_alias=False, by_name=True)
        except ValidationError as error:
            failures = _row_issues(error, indexes, name, row_number)
            if issues is None:
                raise RowExc(failures) from error
            issues.extend(failures)
        else:
            yield record


def _header_indexes(
    headers: tuple[object, ...],
    columns: tuple[ReadColumn, ...],
    name: str,
    row: int,
) -> dict[str, int]:
    end = len(headers)
    while end and headers[end - 1] is None:
        end -= 1

    actual: dict[str, int] = {}
    for index, value in enumerate(headers[:end]):
        if not isinstance(value, str) or not (label := value.strip()):
            column = get_column_letter(index + 1)
            raise HeaderExc(name, row, f"invalid title in column {column}")
        if label in actual:
            raise HeaderExc(name, row, f"duplicate title {label!r}")
        actual[label] = index

    indexes: dict[str, int] = {}
    missing: list[str] = []
    for column in columns:
        position = actual.get(column.title)
        if position is not None:
            indexes[column.field] = position
        elif column.required:
            missing.append(column.title)
    if missing:
        raise HeaderExc(name, row, f"missing columns {', '.join(missing)}")
    if not indexes:
        raise HeaderExc(name, row, "no model columns found")
    return indexes


def _select_values(
    positions: tuple[int, ...],
) -> Callable[[tuple[object, ...]], tuple[object, ...]]:
    if len(positions) == 1:
        index = positions[0]
        return lambda row: (row[index],)
    select = cast(
        Callable[..., Callable[[tuple[object, ...]], tuple[object, ...]]], itemgetter
    )
    return select(*positions)


def _row_issues(
    error: ValidationError, indexes: dict[str, int], name: str, row: int
) -> tuple[RowIssue, ...]:
    issues: list[RowIssue] = []
    for detail in error.errors(include_url=False, include_input=False):
        field = detail["loc"]
        index = None
        if field:
            key = str(field[0])
            index = indexes.get(key)
        column = get_column_letter(index + 1) if index is not None else None
        issue = RowIssue(name, row, column, field, detail["msg"])
        issues.append(issue)
    return tuple(issues)
