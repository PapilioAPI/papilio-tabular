<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Tabular">
  </picture>
  <h1>Papilio Tabular</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-tabular/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="https://pypi.org/project/papilio-tabular/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-tabular?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-tabular/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-tabular/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-tabular/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-tabular/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-tabular/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-tabular/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-tabular/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-tabular/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

خواندن و نوشتن ردیف‌های داده در متن جداشده، JSON Lines و Excel.

فرمت و مدل Pydantic هر ردیف را انتخاب کنید. داخل محدودهٔ خواندن، ردیف‌ها را به‌تدریج پردازش کنید.

## نصب

<div dir="ltr">

```sh
python -m pip install "papilio-tabular[jsonl]"
```

</div>

## نمونهٔ استفاده

یک مدل در فایل JSON Lines بنویسید و دوباره به صورت مدل بخوانید. هر سطر یک رکورد مستقل است.

<div dir="ltr">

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

</div>

## امکانات اختیاری

`all`, `delimited`, `dishka`, `excel`, `jsonl`

<div dir="ltr">

```sh
python -m pip install "papilio-tabular[delimited]"
```

</div>

## راهنماهای کاربردی

- [Excel](https://github.com/PapilioAPI/papilio-tabular/blob/main/docs/excel.md)
- [CSV and TSV](https://github.com/PapilioAPI/papilio-tabular/blob/main/docs/delimited.md)
- [JSON Lines](https://github.com/PapilioAPI/papilio-tabular/blob/main/docs/jsonl.md)

## بسته‌های مرتبط

[`papilio-docs`](https://github.com/PapilioAPI/papilio-docs) · [`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-tabular/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-tabular/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-tabular/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-tabular/blob/main/SECURITY.md)

</div>
