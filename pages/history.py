
import streamlit as st
import pandas as pd

from src.storage import load_history, clear_history
from src.ui import page_header, section_title


def render():
    page_header(
        "NØVA / ARCHIVE",
        "Талдау тарихы",
        "Бұрын орындалған тексерулер мен олардың нәтижелерін қараңыз."
    )

    cases = load_history()

    if not cases:
        st.markdown(
            """
            <div class="glass-card" style="text-align:center;padding:40px;">
                <div style="font-size:42px;">◷</div>
                <h3 style="color:#eaf5ff;">Тарих әзірге бос</h3>
                <p style="color:#91abc9;">
                    Алғашқы талдауды орындағаннан кейін нәтижелер осында сақталады.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        return

    total = len(cases)
    high = sum(c.get("risk") == "HIGH" for c in cases)
    medium = sum(c.get("risk") == "MEDIUM" for c in cases)
    low = sum(c.get("risk") == "LOW" for c in cases)

    section_title("Жалпы статистика")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Барлық тексеру", total)
    c2.metric("Жоғары қауіп", high)
    c3.metric("Орташа қауіп", medium)
    c4.metric("Төмен қауіп", low)

    st.markdown("")
    section_title("Тексеру жазбалары")

    df = pd.DataFrame(cases)

    columns = [
        column for column in [
            "id", "date", "target", "category",
            "risk", "score", "details"
        ]
        if column in df.columns
    ]

    display_df = df[columns].copy()

    if "date" in display_df.columns:
        display_df["date"] = pd.to_datetime(
            display_df["date"],
            errors="coerce"
        ).dt.strftime("%d.%m.%Y %H:%M")

    display_df = display_df.rename(columns={
        "id": "Нөмір",
        "date": "Күні мен уақыты",
        "target": "Тексерілген нысан",
        "category": "Талдау түрі",
        "risk": "Қауіп деңгейі",
        "score": "Қауіп ұпайы",
        "details": "Түсіндірме"
    })

    st.dataframe(
        display_df,
        width="stretch",
        hide_index=True
    )

    section_title("Нәтижелерді жүктеу")

    csv_data = display_df.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        "⬇  CSV есебін жүктеу",
        data=csv_data,
        file_name="nova_taldau_tarihy.csv",
        mime="text/csv",
        width="stretch"
    )

    st.markdown("---")
    section_title("Тарихты басқару")

    if st.button("Талдау тарихын тазарту", width="stretch"):
        st.session_state["nova_confirm_clear"] = True

    if st.session_state.get("nova_confirm_clear"):
        st.warning("Барлық сақталған жазбаны жоюға сенімдісіз бе?")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Иә, тазарту"):
                clear_history()
                st.session_state["nova_confirm_clear"] = False
                st.rerun()

        with col2:
            if st.button("Болдырмау"):
                st.session_state["nova_confirm_clear"] = False
                st.rerun()
