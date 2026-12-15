from collections.abc import Callable
from dataclasses import dataclass
from typing import Generic, TypeVar

from openpyxl.utils.cell import column_index_from_string, coordinate_from_string

from ._model import model_fields, projection
from ._values import OutputValue

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class Cell:
    """Map a template field to a worksheet and A1 address."""

    sheet: str
    address: str


@dataclass(frozen=True, slots=True)
class TemplateData:
    cells: tuple[tuple[Cell, OutputValue], ...]


class Template(Generic[T]):
    """Compile the cell addresses used when filling a workbook."""

    def __init__(self, model: type[T], /) -> None:
        cells: dict[str, Cell] = {}
        for field in model_fields(model):
            cell = next(
                (item for item in field.metadata if isinstance(item, Cell)), None
            )
            if cell is not None:
                address = cell.address.upper()
                column, row = coordinate_from_string(address)
                if column_index_from_string(column) > 16_384 or row > 1_048_576:
                    raise ValueError(f"Excel cell {cell.address!r} is out of bounds.")
                cells[field.name] = Cell(cell.sheet, f"{column}{row}")

        values = cells.values()
        unique = set(values)
        if not cells or len(unique) != len(cells):
            raise ValueError("An Excel template needs at least one unique cell.")

        self._cells = tuple(values)
        cells_tuple = tuple(cells)
        self._project: Callable[[T], tuple[OutputValue, ...]] = projection(cells_tuple)

    def data(self, model: T, /) -> TemplateData:
        """Bind one model to the template's cell addresses."""
        values = self._project(model)
        pairs = zip(self._cells, values)
        pairs_tuple = tuple(pairs)
        return TemplateData(pairs_tuple)
