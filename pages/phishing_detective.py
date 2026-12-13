
import streamlit as st

from src.security import analyze_message
from src.storage import save_case
from src.ui import page_header, section_title


def render():
    page_header(
        "NØVA / MESSAGE INTELLIGENCE",
        "Фишингті анықтау",
        "Күдікті хабарламаларды зерттеп, алдау белгілерін анықтаңыз."
    )

    section_title(
        "Хабарлама мәтіні",
        "Талдау үшін күдікті SMS, электрондық хат немесе хабарламаны енгізіңіз."
    )

    message = st.text_area(
        "Хабарлама",
        height=190,
        placeholder=(
            "Мысалы: Сіздің аккаунтыңыз бұғатталады! "
            "Дереу растау үшін сілтемеге өтіңіз..."
        ),
        key="nova_message_input"
    )

    if st.button(
        "✉  Хабарламаны талдау",
        type="primary",
        width="stretch"
    ):
        if not message.strip():
            st.warning("Алдымен хабарлама мәтінін енгізіңіз.")
        else:
            result = analyze_message(message)

            st.session_state["nova_message_result"] = result

            save_case(
                target=message[:100],
                category="Хабарлама талдауы",
                risk=result["risk"],
                score=result["score"],
                details="; ".join(result["reasons"])
            )

    result = st.session_state.get("nova_message_result")

    if result:
        st.markdown("---")
        section_title("Талдау нәтижесі")

        labels = {
            "HIGH": "ЖОҒАРЫ ҚАУІП",
            "MEDIUM": "ОРТАША ҚАУІП",
            "LOW": "ТӨМЕН ҚАУІП"
        }

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Қауіп ұпайы", f"{result['score']}/100")

        with col2:
            st.metric(
                "Қауіп деңгейі",
                labels.get(result["risk"], "АНЫҚТАЛМАҒАН")
            )

        st.progress(result["score"] / 100)

        if result["risk"] == "HIGH":
            st.error("Хабарламада фишингке тән бірнеше белгі табылды.")
        elif result["risk"] == "MEDIUM":
            st.warning("Хабарламада күдікті белгілер бар.")
        else:
            st.success("Айқын фишинг белгілері анықталған жоқ.")

        section_title("Анықталған белгілер")

        for reason in result["reasons"]:
            st.write("◆", reason)

        if result.get("links"):
            section_title("Хабарламадағы сілтемелер")

            for link in result["links"]:
                st.code(link, language=None)

            st.warning(
                "Белгісіз сілтемелерді ашпаңыз және жеке деректеріңізді енгізбеңіз."
            )

    st.markdown("---")
    st.caption(
        "Талдау мәтіндегі белгілі фишинг сөздері мен тіркестеріне "
        "негізделеді. Бұл эвристикалық әдіс, толыққанды AI моделі емес."
    )
