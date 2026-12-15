from collections.abc import Callable
from dataclasses import MISSING, dataclass, fields, is_dataclass
from operator import attrgetter
from typing import cast, get_type_hints

from pydantic import BaseModel

from ._values import OutputValue


@dataclass(frozen=True, slots=True)
class ModelField:
    name: str
    required: bool
    metadata: tuple[object, ...]


def model_fields(model: type[object]) -> tuple[ModelField, ...]:
    result: list[ModelField] = []
    if issubclass(model, BaseModel):
        for name, info in model.model_fields.items():
            required = info.is_required()
            metadata = tuple(info.metadata)
            item = ModelField(name, required, metadata)
            result.append(item)
        return tuple(result)

    if is_dataclass(model):
        declared = fields(model)
        hints = (
            get_type_hints(model, include_extras=True)
            if any(field.init and isinstance(field.type, str) for field in declared)
            else {}
        )
        for field in declared:
            if not field.init:
                continue
            annotation = hints.get(field.name, field.type)
            metadata = getattr(annotation, "__metadata__", ())
            required = field.default is MISSING and field.default_factory is MISSING
            item = ModelField(field.name, required, metadata)
            result.append(item)
        return tuple(result)

    raise TypeError("An Excel model must be a Pydantic model or a dataclass.")


def projection(names: tuple[str, ...]) -> Callable[[object], tuple[OutputValue, ...]]:
    if len(names) == 1:
        read_field: object = attrgetter(names[0])
        getter = cast(Callable[[object], OutputValue], read_field)
        return lambda model: (getter(model),)

    read_fields: object = attrgetter(*names)
    return cast(Callable[[object], tuple[OutputValue, ...]], read_fields)
