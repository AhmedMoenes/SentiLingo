"""Validate uploaded feedback and create a safe CSV download."""

from __future__ import annotations

import csv
import io

from src.product_model import ModelBundle, validate_text


MAX_UPLOAD_BYTES = 1_000_000
MAX_BATCH_ROWS = 1_000
OUTPUT_COLUMNS = ("sentiment", "model_probability", "error")


def parse_csv(raw: bytes) -> tuple[list[dict[str, str]], list[str]]:
    if len(raw) > MAX_UPLOAD_BYTES:
        raise ValueError("CSV is over 1 MB. Upload a smaller sample for this demo.")
    try:
        content = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError("CSV must be UTF-8 encoded. Export it as UTF-8 CSV and try again.") from exc

    reader = csv.DictReader(io.StringIO(content, newline=""))
    columns = reader.fieldnames or []
    if not columns or any(not name for name in columns) or len(columns) != len(set(columns)):
        raise ValueError("CSV needs one header row with unique, nonempty column names.")
    if set(columns) & set(OUTPUT_COLUMNS):
        raise ValueError("CSV already has a result column. Rename it before uploading.")

    rows = []
    for row in reader:
        if len(rows) >= MAX_BATCH_ROWS:
            raise ValueError("CSV is over 1,000 rows. Upload a smaller sample for this demo.")
        if None in row:
            raise ValueError("At least one CSV row has more fields than the header.")
        rows.append(row)
    if not rows:
        raise ValueError("CSV has headers but no data rows.")
    return rows, columns


def analyze_rows(
    rows: list[dict[str, str]], text_column: str, model: ModelBundle
) -> list[dict[str, str]]:
    if not rows or text_column not in rows[0]:
        raise ValueError("Choose a text column from the uploaded CSV.")

    output = []
    valid_texts = []
    valid_indices = []
    for index, row in enumerate(rows):
        result = {**row, **dict.fromkeys(OUTPUT_COLUMNS, "")}
        try:
            validate_text(row[text_column])
            valid_texts.append(row[text_column])
            valid_indices.append(index)
        except ValueError as exc:
            result["error"] = str(exc)
        output.append(result)

    for index, prediction in zip(valid_indices, model.predict(valid_texts), strict=True):
        output[index]["sentiment"] = prediction.label
        output[index]["model_probability"] = f"{prediction.probability:.4f}"
    return output


def export_csv(rows: list[dict[str, str]]) -> bytes:
    if not rows:
        return b""
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=list(rows[0]))
    writer.writeheader()
    for row in rows:
        writer.writerow({key: _safe_cell(value) for key, value in row.items()})
    return output.getvalue().encode("utf-8-sig")


def _safe_cell(value: object) -> str:
    """Stop text from becoming a spreadsheet formula after download."""
    cell = "" if value is None else str(value)
    return "'" + cell if cell.lstrip().startswith(("=", "+", "-", "@")) else cell
