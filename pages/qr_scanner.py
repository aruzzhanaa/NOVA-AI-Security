
import streamlit as st
import cv2
import numpy as np

from PIL import Image
from urllib.parse import urlparse

from src.security import analyze_url
from src.storage import save_case
from src.ui import page_header, section_title


def render():
    page_header(
        "NØVA / QR VISION",
        "QR-кодты талдау",
        "QR-кодтың ішіндегі ақпаратты оқып, ықтимал қауіптерін анықтаңыз."
    )

    section_title(
        "QR-кодты жүктеу",
        "PNG, JPG, JPEG немесе WEBP форматындағы суретті таңдаңыз."
    )

    uploaded_file = st.file_uploader(
        "QR-код суреті",
        type=["png", "jpg", "jpeg", "webp"],
        key="nova_qr_upload"
    )

    if uploaded_file is None:
        st.info("Талдауды бастау үшін QR-код суретін жүктеңіз.")
        return

    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.image(
            image,
            caption="Жүктелген QR-код",
            width="stretch"
        )

    if st.button("▦  QR-кодты талдау", type="primary",
                width="stretch"):

        image_array = np.array(image)
        detector = cv2.QRCodeDetector()

        decoded_text, points, _ = detector.detectAndDecode(image_array)

        if not decoded_text:
            st.error(
                "QR-код оқылмады. Суреттің сапасын тексеріп, "
                "қайта жүктеп көріңіз."
            )
            return

        st.session_state["nova_qr_text"] = decoded_text

        with col2:
            st.success("QR-код сәтті оқылды.")

        st.markdown("---")
        section_title("Оқылған ақпарат")

        st.code(decoded_text, language=None)

        parsed = urlparse(
            decoded_text if "://" in decoded_text
            else "http://" + decoded_text
        )

        if parsed.hostname:
            result = analyze_url(decoded_text)

            save_case(
                target=decoded_text,
                category="QR-кодтағы сілтеме",
                risk=result["risk"],
                score=result["score"],
                details="; ".join(result["reasons"])
            )

            st.subheader("Сілтеменің қауіп деңгейі")

            col_a, col_b = st.columns(2)

            with col_a:
                st.metric("Қауіп ұпайы", f"{result['score']}/100")

            with col_b:
                st.metric("Қауіп деңгейі", result["risk"])

            st.progress(result["score"] / 100)

            for reason in result["reasons"]:
                st.write("◆", reason)

            st.warning(
                "Қауіпсіздігіне көз жеткізбей, QR-кодтағы "
                "сілтемені ашпаңыз."
            )
        else:
            save_case(
                target=decoded_text[:100],
                category="QR-кодтағы мәтін",
                risk="UNKNOWN",
                score=0,
                details="QR-кодтан мәтіндік ақпарат оқылды."
            )

            st.info(
                "QR-кодтан мәтіндік ақпарат алынды. "
                "Бұл ақпарат автоматты түрде қауіпсіз деп танылмайды."
            )

    st.markdown("---")
    st.caption(
        "QR-кодтағы сілтемелер автоматты түрде ашылмайды. "
        "Талдау тек оқылған ақпаратқа негізделеді."
    )
