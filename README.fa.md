<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Tabular">
  </picture>
  <h1>Papilio Tabular</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

خواندن و نوشتن ردیف‌های داده در متن جداشده، JSON Lines و Excel.

فرمت و مدل Pydantic هر ردیف را انتخاب کنید. داخل محدودهٔ خواندن، ردیف‌ها را به‌تدریج پردازش کنید.

## نصب از سورس

نسخهٔ توسعه • پایتون >=3.11. در محیط مجازی و از ریشهٔ مخزن اجرا کنید.

```sh
python -m pip install ".[jsonl]"
```

برای نمونهٔ زیر • `jsonl`

## نمونه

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

## امکانات اختیاری

`all`, `delimited`, `dishka`, `excel`, `jsonl`

نمونهٔ نصب

```sh
python -m pip install ".[delimited]"
```

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-tabular/issues)
