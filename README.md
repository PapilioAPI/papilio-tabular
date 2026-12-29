<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Tabular">
  </picture>
  <h1>Papilio Tabular</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-tabular/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-tabular/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-tabular?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-tabular/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-tabular/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-tabular/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-tabular/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-tabular/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-tabular/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-tabular/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-tabular/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Read and write rows in delimited text, JSON Lines and Excel files.

Pick an input format and supply a Pydantic row model. Consume records incrementally inside the reader context.

## Installation

```sh
python -m pip install "papilio-tabular[jsonl]"
```

## Quickstart

Write a typed record to JSON Lines and read it back as a model. Each line is a separate record.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from pydantic import BaseModel
from papilio_tabular.jsonl import Jsonl

class Row(BaseModel):
    id: int

items = Jsonl(Row)
with TemporaryDirectory() as folder:
    path = Path(folder) / "rows.jsonl"
    items.write(path, [Row(id=7)])
    with items.iter_read(path) as rows:
        assert next(rows).id == 7
```

## Optional features

`all`, `delimited`, `dishka`, `excel`, `jsonl`

```sh
python -m pip install "papilio-tabular[delimited]"
```

## Guides

- [Excel](https://github.com/PapilioAPI/papilio-tabular/blob/main/docs/excel.md)
- [CSV and TSV](https://github.com/PapilioAPI/papilio-tabular/blob/main/docs/delimited.md)
- [JSON Lines](https://github.com/PapilioAPI/papilio-tabular/blob/main/docs/jsonl.md)

## Related packages

[`papilio-docs`](https://github.com/PapilioAPI/papilio-docs) · [`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-tabular/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-tabular/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-tabular/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-tabular/blob/main/SECURITY.md)
