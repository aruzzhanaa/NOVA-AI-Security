
import streamlit as st
import joblib

from pathlib import Path
from src.ui import page_header, section_title


ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "url_model.pkl"


def render():
    page_header(
        "NØVA / MACHINE LEARNING",
        "AI модельдер зертханасы",
        "Жобада қолданылатын машиналық оқыту моделінің құрылымы мен мүмкіндіктерін зерттеңіз."
    )

    section_title("Модель туралы ақпарат")

    if not MODEL_PATH.exists():
        st.warning(
            "Оқытып дайындалған модель файлы табылмады. "
            "models/url_model.pkl файлын тексеріңіз."
        )
        return

    try:
        model = joblib.load(MODEL_PATH)

        st.success("Модель файлы сәтті жүктелді.")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(
                '<div class="glass-card">'
                '<div class="metric-label">Модель түрі</div>'
                f'<div class="metric-value" style="font-size:20px;">'
                f'{type(model).__name__}</div>'
                '</div>',
                unsafe_allow_html=True
            )

        with col2:
            features = getattr(model, "n_features_in_", None)
            st.markdown(
                '<div class="glass-card">'
                '<div class="metric-label">Кіріс белгілерінің саны</div>'
                f'<div class="metric-value">{features if features is not None else "Белгісіз"}</div>'
                '</div>',
                unsafe_allow_html=True
            )

        section_title("Модель параметрлері")

        classes = getattr(model, "classes_", None)
        if classes is not None:
            st.write("**Модель кластары:**")
            st.write([str(value) for value in classes])

        feature_names = getattr(model, "feature_names_in_", None)
        if feature_names is not None:
            st.write("**Қолданылатын белгілер:**")
            st.write([str(value) for value in feature_names])

        st.markdown("---")
        section_title("Машиналық оқыту қалай жұмыс істейді?")

        steps = [
            ("01", "Деректерді жинау", "Модельге оқытуға арналған деректер беріледі."),
            ("02", "Деректерді өңдеу", "Белгілер дайындалып, қажетті форматқа келтіріледі."),
            ("03", "Модельді оқыту", "Алгоритм деректер арасындағы заңдылықтарды үйренеді."),
            ("04", "Болжам жасау", "Оқытылған модель жаңа деректерді жіктей алады.")
        ]

        for number, title, description in steps:
            st.markdown(
                f"""
                <div class="glass-card" style="margin-bottom:10px;">
                    <span style="color:#55cfff;font-weight:800;">{number}</span>
                    <span style="color:#eaf5ff;font-weight:700;margin-left:12px;">
                        {title}
                    </span>
                    <div style="color:#91abc9;margin-top:8px;font-size:13px;">
                        {description}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.info(
            "Бұл бет модель файлының құрылымын көрсетеді. "
            "Нақты дәлдік көрсеткіштері оқыту нәтижелерінен алынуы керек."
        )

    except Exception as error:
        st.error(f"Модельді жүктеу кезінде қате пайда болды: {error}")
