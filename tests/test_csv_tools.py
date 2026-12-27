import pytest

from csv_tools import aggregate_by_group, describe_columns, filter_rows, load_csv

CSV_TEXT = """ville,produit,quantite,prix_unitaire,date
Paris,A,10,5.5,2026-01-05
Lyon,B,3,12.0,2026-01-07
Paris,B,2,12.0,2026-01-08
Marseille,A,7,5.5,2026-01-09
Lyon,A,,5.5,2026-01-10
"""


@pytest.fixture
def csv_text() -> str:
    return CSV_TEXT


def test_load_csv_structure(csv_text):
    result = load_csv(csv_text)
    assert "error" not in result
    assert result["columns"] == ["ville", "produit", "quantite", "prix_unitaire", "date"]
    assert result["row_count"] == 5
    assert len(result["preview"]) == 5
    assert result["preview"][0]["ville"] == "Paris"


def test_load_csv_empty():
    result = load_csv("")
    assert "error" in result


def test_load_csv_duplicate_columns():
    result = load_csv("a,a\n1,2\n")
    assert "error" in result


def test_describe_columns_types_and_nulls(csv_text):
    result = describe_columns(csv_text)
    assert isinstance(result, list)
    by_name = {col["column"]: col for col in result}
    assert by_name["ville"]["type"] == "text"
    assert by_name["ville"]["distinct_count"] == 3
    assert by_name["quantite"]["type"] == "number"
    assert by_name["quantite"]["null_count"] == 1
    assert by_name["prix_unitaire"]["type"] == "number"
    assert by_name["date"]["type"] == "date"


def test_filter_rows_eq(csv_text):
    result = filter_rows(csv_text, "ville", "eq", "Paris")
    assert result["total_matches"] == 2
    assert all(row["ville"] == "Paris" for row in result["rows"])


def test_filter_rows_numeric_comparison_skips_empty(csv_text):
    result = filter_rows(csv_text, "quantite", "gt", "5")
    assert result["total_matches"] == 2
    quantities = {row["quantite"] for row in result["rows"]}
    assert quantities == {"10", "7"}


def test_filter_rows_contains_case_insensitive(csv_text):
    result = filter_rows(csv_text, "ville", "contains", "par")
    assert result["total_matches"] == 2


def test_filter_rows_unknown_column(csv_text):
    result = filter_rows(csv_text, "inconnue", "eq", "x")
    assert "error" in result
    assert "ville" in result["error"]


def test_filter_rows_unknown_operator(csv_text):
    result = filter_rows(csv_text, "ville", "approx", "Paris")
    assert "error" in result


def test_aggregate_count_rows_per_group(csv_text):
    result = aggregate_by_group(csv_text, "ville", [{"function": "count"}])
    assert isinstance(result, list)
    counts = {entry["ville"]: entry["row_count"] for entry in result}
    assert counts == {"Paris": 2, "Lyon": 2, "Marseille": 1}


def test_aggregate_sum_skips_empty_values(csv_text):
    result = aggregate_by_group(
        csv_text, "ville", [{"column": "quantite", "function": "sum"}]
    )
    sums = {entry["ville"]: entry["sum_quantite"] for entry in result}
    assert sums == {"Paris": 12.0, "Lyon": 3.0, "Marseille": 7.0}


def test_aggregate_avg_and_max(csv_text):
    result = aggregate_by_group(
        csv_text,
        "produit",
        [
            {"column": "prix_unitaire", "function": "avg", "label": "prix_moyen"},
            {"column": "quantite", "function": "max", "label": "max_quantite"},
        ],
    )
    by_product = {entry["produit"]: entry for entry in result}
    assert by_product["A"]["prix_moyen"] == 5.5
    assert by_product["A"]["max_quantite"] == 10.0
    assert by_product["B"]["prix_moyen"] == 12.0


def test_aggregate_unknown_group_column(csv_text):
    result = aggregate_by_group(csv_text, "inconnue", [{"function": "count"}])
    assert "error" in result


def test_aggregate_non_numeric_column(csv_text):
    result = aggregate_by_group(
        csv_text, "ville", [{"column": "ville", "function": "sum"}]
    )
    assert "error" in result


def test_semicolon_delimiter_and_decimal_comma():
    text = "ville;quantite\nParis;1,5\nLyon;2,5\n"
    described = describe_columns(text)
    by_name = {col["column"]: col for col in described}
    assert by_name["quantite"]["type"] == "number"
    result = aggregate_by_group(text, "ville", [{"column": "quantite", "function": "sum"}])
    sums = {entry["ville"]: entry["sum_quantite"] for entry in result}
    assert sums == {"Paris": 1.5, "Lyon": 2.5}
