"""The user-facing screens in the current SentiLingo demo."""

from __future__ import annotations

import html
from collections import Counter

import streamlit as st

from app.csv_io import analyze_rows, export_csv, parse_csv
from src.product_model import LABELS, MAX_TEXT_LENGTH, ModelBundle, validate_text


EXAMPLES = {
    "Choose an example (optional)": "",
    "Positive example": "الخدمة كانت ممتازة والطلب وصل في معاده.",
    "Neutral example": "ممكن أعرف مواعيد خدمة العملاء؟",
    "Negative example": "الطلب اتأخر ومحدش رد عليا من الدعم.",
}


def heading(title: str, subtitle: str) -> None:
    st.markdown(
        f'<div class="sl-hero"><h1>{html.escape(title)}</h1>'
        f'<p>{html.escape(subtitle)}</p></div>',
        unsafe_allow_html=True,
    )


def scope_notice() -> None:
    st.info(
        "**Current working language: Egyptian Arabic.** English and MSA are planned, "
        "but their datasets and models have not passed acceptance yet. "
        "Predictions use a small synthetic-data baseline."
    )


def render_overview(evidence: dict) -> None:
    heading("SentiLingo", "Explore customer sentiment with transparent model evidence.")
    scope_notice()
    cards = (
        ("Analyze one message", "Paste Egyptian Arabic feedback and see its sentiment."),
        ("Analyze a CSV", "Choose a message column, process up to 1,000 rows, and export."),
        ("Inspect evidence", "See validation scores, class errors, and dataset limits."),
    )
    for column, (title, description) in zip(st.columns(3), cards, strict=True):
        with column.container(border=True):
            st.subheader(title)
            st.write(description)

    st.subheader("Current release")
    a, b, c = st.columns(3)
    a.metric("Egyptian dataset", "450 records")
    b.metric("Validation macro-F1", f"{evidence['macro_f1']:.4f}")
    c.metric("Reserved test records", evidence["test_count_reserved"])
    st.caption(
        "This score comes from Egyptian synthetic-data Validation. "
        "It is not a result on real customer feedback or all three languages."
    )


def render_analyze_text(model: ModelBundle) -> None:
    heading("Analyze Text", "Understand one Egyptian Arabic customer message.")
    scope_notice()
    example = st.selectbox("Example", list(EXAMPLES))
    if st.session_state.get("selected_example") != example:
        st.session_state["customer_message"] = EXAMPLES[example]
        st.session_state["selected_example"] = example
        st.session_state.pop("last_single", None)

    with st.form("single_analysis"):
        message = st.text_area(
            "Customer message", key="customer_message", height=145,
            max_chars=MAX_TEXT_LENGTH + 1, placeholder="اكتب رأي العميل هنا...",
        )
        submitted = st.form_submit_button("Analyze sentiment", type="primary")

    if submitted:
        try:
            validate_text(message)
            st.session_state["last_single"] = (message, model.predict([message])[0])
        except ValueError as exc:
            st.error(str(exc))
            st.session_state.pop("last_single", None)

    if "last_single" in st.session_state:
        original, prediction = st.session_state["last_single"]
        st.subheader("Result")
        st.markdown(
            f'<div class="sl-arabic" lang="ar">{html.escape(original)}</div>',
            unsafe_allow_html=True,
        )
        left, right = st.columns(2)
        left.metric("Predicted sentiment", prediction.label)
        right.metric("Model probability for this label", f"{prediction.probability:.1%}")
        st.caption(
            "Probability is an uncalibrated model estimate, not a guarantee. "
            "This version does not detect language automatically."
        )


def _clear_batch() -> None:
    st.session_state.pop("batch_results", None)


def render_analyze_csv(model: ModelBundle) -> None:
    heading("Analyze CSV", "Process Egyptian Arabic feedback in this session.")
    scope_notice()
    upload = st.file_uploader(
        "Upload UTF-8 CSV with a header row", type=["csv"],
        help="Maximum 1 MB and 1,000 rows for this demo.", on_change=_clear_batch,
    )
    if upload is None:
        st.caption("Upload a CSV, then choose the column containing customer messages.")
        return

    try:
        rows, columns = parse_csv(upload.getvalue())
    except ValueError as exc:
        st.error(str(exc))
        return

    st.write(f"**{len(rows):,} rows** · Columns: {', '.join(columns)}")
    common_names = ("text", "message", "feedback", "review")
    suggested = next((i for i, name in enumerate(columns) if name.lower() in common_names), 0)
    text_column = st.selectbox("Which column contains the customer message?", columns, index=suggested)
    st.dataframe(rows[:5], width="stretch", hide_index=True)

    if st.button("Analyze CSV", type="primary"):
        results = analyze_rows(rows, text_column, model)
        st.session_state["batch_results"] = results
        errors = sum(bool(row["error"]) for row in results)
        st.success(
            f"Analyzed {len(results) - errors:,} rows. {errors:,} rows need correction. "
            "Open Results to review and export."
        )


def render_results() -> None:
    heading("Results", "Explore the current batch and download enriched records.")
    rows = st.session_state.get("batch_results")
    if not rows:
        st.info("No batch results yet. Use Analyze CSV first.")
        return

    counts = Counter(row["sentiment"] for row in rows if not row["error"])
    columns = st.columns(4)
    for column, (title, value) in zip(
        columns,
        (("Processed", sum(counts.values())), *[(label, counts[label]) for label in LABELS]),
        strict=True,
    ):
        column.metric(title, value)

    errors = len(rows) - sum(counts.values())
    if errors:
        st.warning(f"{errors} row(s) were not analyzed. Their errors are shown below.")
    filter_by = st.selectbox("Filter rows", ["All", *LABELS, "Errors"])
    if filter_by == "All":
        filtered = rows
    elif filter_by == "Errors":
        filtered = [row for row in rows if row["error"]]
    else:
        filtered = [row for row in rows if row["sentiment"] == filter_by]
    st.dataframe(filtered, width="stretch", hide_index=True)
    st.download_button(
        "Download enriched CSV", export_csv(rows), file_name="sentilingo_results.csv",
        mime="text/csv", type="primary",
    )
    st.caption("Results live only in this session. Download them before closing or refreshing the app.")


def render_performance(evidence: dict) -> None:
    heading("Model Performance", "See what was measured before using a prediction.")
    st.warning(
        "Validation evidence only. Test is reserved. Scores are from Egyptian "
        "synthetic feedback, not real customer traffic."
    )
    a, b, c = st.columns(3)
    a.metric("Macro-F1", f"{evidence['macro_f1']:.4f}")
    b.metric("Accuracy", f"{evidence['accuracy']:.4f}")
    c.metric("Most-frequent dummy F1", f"{evidence['dummy_macro_f1']:.4f}")

    st.subheader("Per-class evidence")
    st.table([
        {"Sentiment": label, "F1": evidence["class_f1"][label],
         "Recall": evidence["class_recall"][label], "Validation examples": 21}
        for label in LABELS
    ])
    st.subheader("Confusion matrix")
    st.caption("Rows are actual labels; columns are predictions.")
    st.table([
        {"Actual": label, **dict(zip(LABELS, row, strict=True))}
        for label, row in zip(LABELS, evidence["confusion_matrix"], strict=True)
    ])
    st.caption("See docs/egyptian-baseline-v1.md for all ten candidates.")


def render_evidence(model: ModelBundle, evidence: dict) -> None:
    heading("Experiment Evidence", "Trace the demo to its training data and validation run.")
    details = (
        ("Model", evidence["model"]),
        ("Dataset", model.dataset_version),
        ("Training records", model.train_count),
        ("Validation records", evidence["validation_count"]),
        ("Reserved Test records", evidence["test_count_reserved"]),
        ("Selection metric", evidence["selection_metric"]),
        ("Dataset SHA-256", model.dataset_sha256),
    )
    st.table([{"Item": name, "Value": str(value)} for name, value in details])
    st.caption(
        "This view reads versioned files. A later experiment registry can replace "
        "the evidence source without changing prediction screens."
    )


def render_help() -> None:
    heading("Help & Limits", "Use the demo and interpret its output responsibly.")
    st.markdown("""
**Sentiment labels**

- **Negative:** dissatisfaction, complaint, or an unfavorable experience.
- **Neutral:** a factual question or statement without clear praise or complaint.
- **Positive:** praise or a favorable experience.

**Current support:** Egyptian Arabic only. English and MSA will be enabled after
their data and models pass acceptance. Franco-Arabic and mixed-language messages
are not supported.

**CSV format:** UTF-8 with one header row, up to 1 MB and 1,000 rows. Empty or
overly long messages receive a row-level error.

**Privacy:** input is processed in the app server's memory and is not written
to a database. On a hosted app, it travels to the hosting provider. Do not
upload private customer data to a public demo.

**Model limits:** training and validation examples are AI-drafted synthetic text
reviewed by one owner. The displayed probability is uncalibrated. Real-customer
and final Test performance have not been measured.
""")
