# Papilio Tabular architecture

Read and write rows in delimited text, JSON Lines and Excel files.

## Usage boundary

Pick an input format and supply a Pydantic row model. Consume records incrementally inside the reader context.

## Package boundary

The repository builds `papilio_tabular` from the directory of the same name at the repository root. Start at [the public API](papilio_tabular/__init__.py).

The package groups its public code under `delimited`, `excel`, `jsonl`.

This package has no runtime dependency on another Papilio project.
