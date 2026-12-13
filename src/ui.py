
from pathlib import Path
import streamlit as st


ROOT = Path(__file__).resolve().parent.parent


def load_css():
    css_path = ROOT / "style.css"

    if css_path.exists():
        css = css_path.read_text(encoding="utf-8")
        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )


def page_header(kicker, title, description):
    st.markdown(
        f"""
        <div class="fade-in">
            <div class="page-kicker">{kicker}</div>
            <div class="page-title">{title}</div>
            <div class="page-description">{description}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def glass_card(title, value, description="", icon="✦"):
    st.markdown(
        f"""
        <div class="glass-card fade-in">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{title}</div>
            <div class="metric-value">{value}</div>
            <div style="color:#8ca5c5;font-size:12px;margin-top:7px">
                {description}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def section_title(title, subtitle=""):
    st.markdown(f"### {title}")

    if subtitle:
        st.caption(subtitle)
