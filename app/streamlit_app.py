"""Start the SentiLingo Streamlit demo."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import streamlit as st


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app import pages  # noqa: E402
from src.product_model import SELECTED_CANDIDATE, load_model  # noqa: E402


PAGES = (
    "Overview", "Analyze Text", "Analyze CSV", "Results",
    "Model Performance", "Experiment Evidence", "Help & Limits",
)
EVIDENCE_PATH = ROOT / "app/evidence/egyptian_validation_v1.json"
STYLE_PATH = ROOT / "app/styles.css"


@st.cache_resource(show_spinner="Preparing the Egyptian baseline from frozen Train data...")
def current_model():
    return load_model()


def main() -> None:
    st.set_page_config(page_title="SentiLingo", page_icon="💬", layout="wide")
    st.markdown(f"<style>{STYLE_PATH.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

    with st.sidebar:
        st.title("SentiLingo")
        st.caption("Customer sentiment · Demo v0")
        page = st.radio("Navigate", PAGES)
        st.divider()
        st.caption("Egyptian Arabic baseline v1")
        st.caption("English and MSA: pending")

    try:
        evidence = json.loads(EVIDENCE_PATH.read_text(encoding="utf-8"))
        model = current_model()
        if evidence["dataset_sha256"] != model.dataset_sha256:
            raise ValueError("Model data and displayed evidence use different dataset versions.")
        if evidence["candidate_id"] != SELECTED_CANDIDATE:
            raise ValueError("Displayed evidence does not match the selected model.")
    except (OSError, ValueError, KeyError) as exc:
        st.error(f"The frozen dataset or evidence is unavailable: {exc}")
        st.stop()

    if page == "Overview":
        pages.render_overview(evidence)
    elif page == "Analyze Text":
        pages.render_analyze_text(model)
    elif page == "Analyze CSV":
        pages.render_analyze_csv(model)
    elif page == "Results":
        pages.render_results()
    elif page == "Model Performance":
        pages.render_performance(evidence)
    elif page == "Experiment Evidence":
        pages.render_evidence(model, evidence)
    else:
        pages.render_help()


if __name__ == "__main__":
    main()
