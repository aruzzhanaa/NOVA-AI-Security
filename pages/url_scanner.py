
import streamlit as st

from src.security import analyze_url
from src.storage import save_case
from src.ui import page_header, section_title


def render():
    page_header(
        "NØVA / ҚАУІПТІ ТАЛДАУ",
        "Сілтемелерді талдау",
        "URL мекенжайын тексеріп, оның ықтимал қауіп деңгейін анықтаңыз."
    )

    st.markdown("")
    section_title(
        "Сілтемені енгізу",
        "Тексергіңіз келетін URL мекенжайын төменге жазыңыз."
    )

    url = st.text_input(
        "URL мекенжайы",
        placeholder="Мысалы: https://example.com",
        key="nova_url_input"
    )

    analyze_button = st.button(
        "⌕  Сілтемені талдау",
        width="stretch",
        type="primary"
    )

    if analyze_button:
        if not url.strip():
            st.warning("Алдымен сілтеме енгізіңіз.")
        else:
            result = analyze_url(url)

            st.session_state["nova_url_result"] = result
            st.session_state["nova_url_target"] = url

            save_case(
                target=url,
                category="URL талдауы",
                risk=result["risk"],
                score=result["score"],
                details="; ".join(result["reasons"])
            )

    result = st.session_state.get("nova_url_result")
    target = st.session_state.get("nova_url_target")

    if result:
        st.markdown("---")
        section_title("Талдау нәтижесі", "Жүйе анықтаған қауіп белгілері")

        risk = result["risk"]
        score = result["score"]

        labels = {
            "HIGH": ("ЖОҒАРЫ ҚАУІП", "error"),
            "MEDIUM": ("ОРТАША ҚАУІП", "warning"),
            "LOW": ("ТӨМЕН ҚАУІП", "success"),
            "UNKNOWN": ("АНЫҚТАЛМАҒАН", "info")
        }

        label, message_type = labels.get(
            risk, ("АНЫҚТАЛМАҒАН", "info")
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Қауіп ұпайы", f"{score}/100")

        with col2:
            st.metric("Қауіп деңгейі", label)

        with col3:
            st.metric("Домен", result.get("domain") or "Белгісіз")

        st.progress(score / 100)

        if message_type == "error":
            st.error("Бұл сілтемеде бірнеше күдікті белгі анықталды.")
        elif message_type == "warning":
            st.warning("Бұл сілтемеде назар аударуды қажет ететін белгілер бар.")
        elif message_type == "success":
            st.success("Айқын күдікті белгілер анықталған жоқ.")
        else:
            st.info("Сілтеменің қауіп деңгейін анықтау мүмкін болмады.")

        section_title("Анықталған белгілер")

        for reason in result["reasons"]:
            st.markdown(
                f"""
                <div class="glass-card" style="margin-bottom:10px;padding:14px;">
                    <span style="color:#55cfff;">◆</span>
                    <span style="color:#e8f5ff;"> {reason}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

        with st.expander("Талдау туралы қосымша ақпарат"):
            st.write("Тексерілген сілтеме:")
            st.code(target or "", language=None)
            st.write(
                "Бұл нәтиже URL құрылымындағы күдікті белгілерге "
                "негізделген эвристикалық талдау арқылы алынды."
            )

    st.markdown("---")
    st.caption(
        "Ескерту: бұл модуль сілтемені автоматты түрде ашпайды. "
        "Талдау эвристикалық ережелерге негізделеді және сайттың "
        "қауіпсіз екеніне толық кепілдік бермейді."
    )
