"""Fixed CSV analysis tools for the analyste-csv agent.

Pure standard-library functions: no code execution, no network, no filesystem
access. Each public function returns a dict; failures are reported as
{"error": ...} data so the model can read them and adapt.
"""

import csv
import io
from datetime import datetime
from typing import Any

from mistralai import agents

PREVIEW_ROWS = 5
SAMPLE_VALUES = 3
MAX_FILTERED_ROWS = 100

FILTER_OPERATORS = {"eq", "neq", "gt", "gte", "lt", "lte", "contains"}
AGGREGATE_FUNCTIONS = {"count", "sum", "avg", "min", "max"}

_TRUE_WORDS = {"true", "false", "vrai", "faux", "oui", "non", "yes", "no"}


class CsvToolError(ValueError):
    pass


def _parse_csv(csv_text: str) -> tuple[list[str], list[dict[str, str]]]:
    if not isinstance(csv_text, str) or not csv_text.strip():
        raise CsvToolError("CSV content is empty.")
    try:
        dialect = csv.Sniffer().sniff(csv_text[:4096], delimiters=",;\t|")
    except csv.Error:
        dialect = csv.excel
    reader = csv.DictReader(io.StringIO(csv_text), dialect=dialect)
    if not reader.fieldnames:
        raise CsvToolError("CSV has no header row.")
    columns = [name.strip() for name in reader.fieldnames]
    if any(not name for name in columns):
        raise CsvToolError("CSV has an empty column name.")
    if len(set(columns)) != len(columns):
        raise CsvToolError("CSV has duplicate column names.")
    rows = []
    for raw in reader:
        row = {
            (key.strip() if isinstance(key, str) else key): value if value is not None else ""
            for key, value in raw.items()
        }
        rows.append(row)
    return columns, rows


def _to_number(value: str) -> float | None:
    text = value.strip()
    if not text:
        return None
    try:
        return float(text)
    except ValueError:
        pass
    if "," in text and "." not in text and text.count(",") == 1:
        try:
            return float(text.replace(",", "."))
        except ValueError:
            return None
    return None


def _is_date(value: str) -> bool:
    text = value.strip()
    for fmt in (None, "%d/%m/%Y", "%d-%m-%Y"):
        try:
            if fmt is None:
                datetime.fromisoformat(text)
            else:
                datetime.strptime(text, fmt)
            return True
        except ValueError:
            continue
    return False


def _infer_type(values: list[str]) -> str:
    non_null = [v for v in values if v.strip()]
    if not non_null:
        return "empty"
    if all(_to_number(v) is not None for v in non_null):
        return "number"
    if all(v.strip().lower() in _TRUE_WORDS for v in non_null):
        return "boolean"
    if all(_is_date(v) for v in non_null):
        return "date"
    return "text"


def _samples(values: list[str]) -> list[str]:
    seen: list[str] = []
    for value in values:
        if value.strip() and value not in seen:
            seen.append(value)
        if len(seen) >= SAMPLE_VALUES:
            break
    return seen


def _error(exc: CsvToolError) -> dict[str, str]:
    return {"error": str(exc)}


@agents.tool
def load_csv(csv_text: str) -> dict[str, Any]:
    """Parse CSV text and return its structure: column names, row count and a preview of the first rows.

    Use this first to validate CSV content obtained from Google Drive, then
    describe_columns, filter_rows or aggregate_by_group with the same text.
    """
    try:
        columns, rows = _parse_csv(csv_text)
    except CsvToolError as exc:
        return _error(exc)
    return {
        "columns": columns,
        "row_count": len(rows),
        "preview": rows[:PREVIEW_ROWS],
    }


@agents.tool
def describe_columns(csv_text: str) -> list[dict[str, Any]] | dict[str, str]:
    """Describe each column of CSV text: inferred type (number, date, boolean, text), null count, distinct value count and sample values.

    Use this to understand the structure of a loaded CSV before filtering or aggregating.
    """
    try:
        columns, rows = _parse_csv(csv_text)
    except CsvToolError as exc:
        return _error(exc)
    description = []
    for column in columns:
        values = [row.get(column, "") for row in rows]
        non_null = [v for v in values if v.strip()]
        description.append(
            {
                "column": column,
                "type": _infer_type(values),
                "null_count": len(values) - len(non_null),
                "distinct_count": len(set(non_null)),
                "samples": _samples(values),
            }
        )
    return description


def _matches(cell: str, operator: str, value: str) -> bool:
    if operator == "contains":
        return value.lower() in cell.lower()
    left_number = _to_number(cell)
    right_number = _to_number(value)
    if left_number is not None and right_number is not None:
        left: Any = left_number
        right: Any = right_number
    else:
        left = cell.strip().lower()
        right = value.strip().lower()
    if operator == "eq":
        return left == right
    if operator == "neq":
        return left != right
    if left_number is None or right_number is None:
        return False
    if operator == "gt":
        return left > right
    if operator == "gte":
        return left >= right
    if operator == "lt":
        return left < right
    if operator == "lte":
        return left <= right
    return False


@agents.tool
def filter_rows(
    csv_text: str, column: str, operator: str, value: str
) -> dict[str, Any]:
    """Filter rows of CSV text where one column matches a condition.

    operator is one of: eq, neq, gt, gte, lt, lte (numeric comparison when both
    sides are numbers, otherwise case-insensitive text) and contains (substring,
    case-insensitive). Returns the total match count and up to 100 matching rows.
    """
    try:
        columns, rows = _parse_csv(csv_text)
        if column not in columns:
            raise CsvToolError(f"Unknown column '{column}'. Available columns: {columns}")
        if operator not in FILTER_OPERATORS:
            raise CsvToolError(
                f"Unknown operator '{operator}'. Available: {sorted(FILTER_OPERATORS)}"
            )
    except CsvToolError as exc:
        return _error(exc)
    matched = [row for row in rows if _matches(row.get(column, ""), operator, value)]
    return {
        "total_matches": len(matched),
        "truncated": len(matched) > MAX_FILTERED_ROWS,
        "rows": matched[:MAX_FILTERED_ROWS],
    }


def _aggregate(
    function: str, column: str | None, rows: list[dict[str, str]]
) -> float | int:
    if function == "count":
        if column and column != "*":
            return sum(1 for row in rows if row.get(column, "").strip())
        return len(rows)
    if not column or column == "*":
        raise CsvToolError(f"Function '{function}' requires a column name.")
    numbers = [n for n in (_to_number(row.get(column, "")) for row in rows) if n is not None]
    if not numbers:
        raise CsvToolError(f"Column '{column}' has no numeric values to aggregate.")
    if function == "sum":
        return round(sum(numbers), 6)
    if function == "avg":
        return round(sum(numbers) / len(numbers), 6)
    if function == "min":
        return min(numbers)
    if function == "max":
        return max(numbers)
    raise CsvToolError(f"Unknown aggregation function '{function}'.")


@agents.tool
def aggregate_by_group(
    csv_text: str, group_by: str, aggregations: list[dict[str, str]]
) -> list[dict[str, Any]] | dict[str, str]:
    """Compute aggregations per group of CSV text.

    group_by is the column whose values define the groups. aggregations is a list
    of {"column": <name>, "function": <count|sum|avg|min|max>, "label": <optional
    output name>}; count may omit the column to count rows. Returns one dict per
    group with the group key and each aggregation result.
    """
    try:
        columns, rows = _parse_csv(csv_text)
        if group_by not in columns:
            raise CsvToolError(f"Unknown column '{group_by}'. Available columns: {columns}")
        if not aggregations:
            raise CsvToolError("At least one aggregation is required.")
        for agg in aggregations:
            function = agg.get("function", "count")
            if function not in AGGREGATE_FUNCTIONS:
                raise CsvToolError(
                    f"Unknown aggregation function '{function}'. Available: {sorted(AGGREGATE_FUNCTIONS)}"
                )
    except CsvToolError as exc:
        return _error(exc)
    groups: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        groups.setdefault(row.get(group_by, ""), []).append(row)
    result = []
    for key, group_rows in groups.items():
        entry: dict[str, Any] = {group_by: key}
        for agg in aggregations:
            function = agg.get("function", "count")
            column = agg.get("column")
            label = agg.get("label") or (
                "row_count" if function == "count" and not column else f"{function}_{column}"
            )
            try:
                entry[label] = _aggregate(function, column, group_rows)
            except CsvToolError as exc:
                return _error(exc)
        result.append(entry)
    return result
