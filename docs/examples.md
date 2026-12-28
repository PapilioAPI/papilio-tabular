# Papilio Tabular examples

> Development checkout · [Install from source](../README.md#install-from-source) first. Use the matching checkout for any Papilio package named in the examples.

## Quickstart

Install the JSON Lines extra on Python 3.11–3.14.

```sh
python -m pip install 'papilio-tabular[jsonl]'
```

Save this as `example.py` and run `python example.py`. It prints `{'ok': 2}`.

```python
from pydantic import BaseModel

from papilio_tabular.jsonl import Jsonl


class Event(BaseModel):
    name: str
    counts: dict[str, int]


files = Jsonl(Event)
files.write("events.jsonl", [Event(name="import", counts={"ok": 2})])
with files.iter_read("events.jsonl") as rows:
    print(next(rows).counts)
```

See the [learning guides](https://github.com/amupouya/papilio-tabular/blob/main/docs/README.md) for all formats and optional
Dishka providers, and the [contributor guide](https://github.com/amupouya/papilio-tabular/blob/main/CONTRIBUTING.md) to verify wheels.

Powered by [Pydantic](https://docs.pydantic.dev/),
[openpyxl](https://openpyxl.readthedocs.io/),
[XlsxWriter](https://xlsxwriter.readthedocs.io/), and Python's native CSV tools.
