
import streamlit as st

from src.storage import load_history
from src.ui import page_header, section_title, glass_card


def render():
    cases = load_history()

    total = len(cases)
    high = sum(c.get("risk") == "HIGH" for c in cases)
    medium = sum(c.get("risk") == "MEDIUM" for c in cases)
    low = sum(c.get("risk") == "LOW" for c in cases)

    page_header(
        "NØVA / ЖҮЙЕГЕ ШОЛУ",
        "Цифрлық қауіпсіздік кеңістігі",
        "Цифрлық ортадағы қауіптерді зерттеп, күдікті ақпаратты талдаңыз."
    )

    st.markdown("")
    section_title("Жүйе көрсеткіштері", "Сақталған тексерулер бойынша статистика")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        glass_card("Барлық тексеру", total, "Жалпы талдау саны", "◈")

    with col2:
        glass_card("Жоғары қауіп", high, "HIGH деңгейі", "⚠")

    with col3:
        glass_card("Орташа қауіп", medium, "MEDIUM деңгейі", "◎")

    with col4:
        glass_card("Төмен қауіп", low, "LOW деңгейі", "✓")

    st.markdown("")
    section_title("Соңғы талдаулар", "Жүйеде сақталған соңғы нәтижелер")

    if not cases:
        st.info(
            "Әзірге тексеру нәтижелері жоқ. "
            "Сілтемелерді немесе QR-кодтарды талдап көріңіз."
        )
    else:
        for case in cases[:5]:
            risk = case.get("risk", "UNKNOWN")
            risk_labels = {
                "HIGH": "ЖОҒАРЫ ҚАУІП",
                "MEDIUM": "ОРТАША ҚАУІП",
                "LOW": "ТӨМЕН ҚАУІП",
                "UNKNOWN": "АНЫҚТАЛМАҒАН"
            }

            with st.container(border=True):
                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"**{case.get('target', 'Белгісіз нысан')}**")
                    st.caption(
                        f"{case.get('category', 'Тексеру')} · "
                        f"{case.get('date', '')}"
                    )

                with col2:
                    st.markdown(f"**{risk_labels.get(risk, risk)}**")
                    st.caption(f"Қауіп ұпайы: {case.get('score', 0)}/100")

    st.markdown("")
    section_title("NØVA мүмкіндіктері")

    features = [
        ("Сілтемелерді талдау", "Күдікті URL мекенжайларын тексеру"),
        ("QR-кодты талдау", "QR кодынан алынған ақпаратты зерттеу"),
        ("Фишингті анықтау", "Алдамшы хабарламалардың белгілерін табу"),
        ("AI модельдер зертханасы", "Машиналық оқыту моделін зерттеу"),
    ]

    columns = st.columns(2)

    for index, (title, description) in enumerate(features):
        with columns[index % 2]:
            st.markdown(
                f"""
                <div class="glass-card fade-in">
                    <div class="metric-label">{title}</div>
                    <div style="color:#91abc9;font-size:13px;margin-top:8px">
                        {description}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.caption(
        "Ескерту: көрсеткіштер сақталған тексеру нәтижелеріне негізделеді. "
        "Жүйе нақты уақыттағы желілік мониторинг жүргізбейді."
    )
