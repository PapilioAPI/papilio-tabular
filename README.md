<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Tabular">
  </picture>
  <h1>Papilio Tabular</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Read and write rows in delimited text, JSON Lines and Excel files.

Pick an input format and supply a Pydantic row model. Consume records incrementally inside the reader context.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install ".[jsonl]"
```

For the example below • `jsonl`

## Example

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

Example installation

```sh
python -m pip install ".[delimited]"
```

## Related packages

[`papilio-docs`](https://github.com/PapilioAPI/papilio-docs) · [`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-tabular/issues)
