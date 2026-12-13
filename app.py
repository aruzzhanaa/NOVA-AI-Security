
import streamlit as st
from pathlib import Path

from src.ui import load_css, page_header, glass_card
from src.storage import load_history

from pages import (
    url_scanner,
    qr_scanner,
    phishing_detective,
    history,
)

# --------------------------------------------------
# БЕТ БАПТАУЛАРЫ
# --------------------------------------------------

st.set_page_config(
    page_title="NØVA | AI Security Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

load_css()

st.markdown("""
<style>
#MainMenu, footer, header {
    visibility: hidden;
}

[data-testid="stSidebar"] {
    display: none;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.nova-top {
    display: flex;
    align-items: center;
    gap: 13px;
    margin-bottom: 35px;
}

.nova-symbol {
    width: 48px;
    height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 15px;
    color: #ffffff;
    font-size: 23px;
    font-weight: 800;
    background: linear-gradient(135deg, #176bff, #00d5ff);
    box-shadow: 0 0 25px rgba(0, 170, 255, .3);
}

.nova-name {
    font-size: 23px;
    font-weight: 800;
    letter-spacing: 3px;
    color: #ffffff;
}

.nova-sub {
    color: #8ca5c5;
    font-size: 11px;
    letter-spacing: 2px;
}

.hero-box {
    padding: 35px;
    border: 1px solid rgba(85, 160, 255, .2);
    border-radius: 25px;
    background:
        radial-gradient(circle at 85% 15%,
        rgba(0, 180, 255, .15), transparent 35%),
        linear-gradient(135deg,
        rgba(17, 39, 75, .85),
        rgba(8, 20, 43, .9));
    margin-bottom: 30px;
    animation: appear .7s ease;
}

.hero-label {
    color: #29c9ff;
    font-size: 12px;
    letter-spacing: 3px;
    font-weight: 700;
    margin-bottom: 12px;
}

.hero-title {
    color: white;
    font-size: clamp(28px, 4vw, 43px);
    font-weight: 800;
    line-height: 1.2;
    margin-bottom: 13px;
}

.hero-description {
    color: #9bb1d0;
    font-size: 15px;
    max-width: 700px;
    line-height: 1.8;
}

.module-card {
    min-height: 205px;
    padding: 23px;
    border: 1px solid rgba(90, 150, 220, .2);
    border-radius: 20px;
    background: rgba(15, 32, 61, .65);
    transition: all .3s ease;
    animation: appear .6s ease;
}

.module-card:hover {
    transform: translateY(-6px);
    border-color: rgba(0, 195, 255, .65);
    box-shadow: 0 12px 35px rgba(0, 130, 255, .13);
}

.module-icon {
    font-size: 29px;
    margin-bottom: 15px;
}

.module-title {
    color: #ffffff;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 8px;
}

.module-description {
    color: #91a8c7;
    font-size: 13px;
    line-height: 1.6;
    min-height: 42px;
}

.module-tag {
    color: #27c9ff;
    font-size: 11px;
    margin-top: 14px;
    letter-spacing: 1px;
}

.section-heading {
    color: #ffffff;
    font-size: 21px;
    font-weight: 700;
    margin: 35px 0 17px 0;
}

.recent-item {
    padding: 13px 16px;
    border: 1px solid rgba(90, 150, 220, .15);
    background: rgba(15, 32, 61, .55);
    border-radius: 13px;
    margin-bottom: 9px;
    color: #dce9ff;
    font-size: 13px;
}

.risk-high { color: #ff667d; }
.risk-medium { color: #ffc65c; }
.risk-low { color: #40e0ae; }

@keyframes appear {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}

div.stButton > button {
    border-radius: 11px;
    min-height: 43px;
    border: 1px solid rgba(50, 170, 255, .35);
    background: linear-gradient(110deg, #1267e8, #087eae);
    color: white;
    font-weight: 650;
    transition: all .25s ease;
}

div.stButton > button:hover {
    border-color: #45d8ff;
    box-shadow: 0 0 18px rgba(0, 190, 255, .25);
    transform: translateY(-2px);
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# БӨЛІМДЕР
# --------------------------------------------------

PAGES = {
    "Сілтемелерді тексеру": url_scanner,
    "QR-кодты тексеру": qr_scanner,
    "Хабарламаларды тексеру": phishing_detective,
    "Талдау тарихы": history,
}

if "nova_page" not in st.session_state:
    st.session_state.nova_page = "Басты бет"


# --------------------------------------------------
# ЖОҒАРҒЫ ЛОГОТИП
# --------------------------------------------------

st.markdown("""
<div class="nova-top">
    <div class="nova-symbol">N</div>
    <div>
        <div class="nova-name">NØVA</div>
        <div class="nova-sub">AI SECURITY INTELLIGENCE</div>
    </div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# БЕТТЕР АРАСЫНДА ӨТУ
# --------------------------------------------------

current_page = st.session_state.nova_page

if current_page != "Басты бет":

    col_back, col_empty = st.columns([1, 5])

    with col_back:
        if st.button("← Басты бетке оралу", width="stretch"):
            st.session_state.nova_page = "Басты бет"
            st.rerun()

    st.markdown("---")

    PAGES[current_page].render()

else:

    # --------------------------------------------------
    # БАСТЫ БЕТ
    # --------------------------------------------------

    cases = load_history()

    total = len(cases)
    high = sum(1 for item in cases if item.get("risk") == "HIGH")
    medium = sum(1 for item in cases if item.get("risk") == "MEDIUM")
    low = sum(1 for item in cases if item.get("risk") == "LOW")

    st.markdown("""
    <div class="hero-box">
        <div class="hero-label">ЦИФРЛЫҚ ҚАУІПСІЗДІК ЖҮЙЕСІ</div>
        <div class="hero-title">
            Цифрлық қауіптерді<br>анықтау және талдау
        </div>
        <div class="hero-description">
            NØVA — күдікті сілтемелерді, QR-кодтарды және
            хабарламаларды талдауға арналған интеллектуалды
            қауіпсіздік платформасы.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Жүйе көрсеткіштері</div>',
        unsafe_allow_html=True
    )

    metric_columns = st.columns(4)

    metrics = [
        ("Жалпы тексеру", total, "Барлық талдаулар", "◈"),
        ("Жоғары қауіп", high, "Қауіпті нәтижелер", "⚠"),
        ("Орташа қауіп", medium, "Күмәнді нәтижелер", "◇"),
        ("Төмен қауіп", low, "Қауіп белгілері аз", "✓"),
    ]

    for column, metric in zip(metric_columns, metrics):
        with column:
            glass_card(
                metric[0],
                metric[1],
                metric[2],
                metric[3]
            )

    st.markdown(
        '<div class="section-heading">Талдау құралдары</div>',
        unsafe_allow_html=True
    )

    modules = [
        {
            "icon": "🔗",
            "title": "Сілтемелерді тексеру",
            "description": "URL мекенжайын талдап, фишинг пен күдікті домен белгілерін анықтау.",
            "tag": "URL ANALYSIS",
            "page": "Сілтемелерді тексеру",
        },
        {
            "icon": "▦",
            "title": "QR-кодты тексеру",
            "description": "QR-кодты сканерлеп, оның ішіндегі сілтеме немесе мәтінді талдау.",
            "tag": "QR SCANNER",
            "page": "QR-кодты тексеру",
        },
        {
            "icon": "✉",
            "title": "Хабарламаларды тексеру",
            "description": "SMS, электрондық пошта және басқа мәтіндерден фишинг белгілерін іздеу.",
            "tag": "MESSAGE ANALYSIS",
            "page": "Хабарламаларды тексеру",
        },
        {
            "icon": "◷",
            "title": "Талдау тарихы",
            "description": "Бұрын тексерілген сілтемелер мен хабарламалардың нәтижелерін қарау.",
            "tag": "CASE HISTORY",
            "page": "Талдау тарихы",
        },
    ]

    card_columns = st.columns(2, gap="large")

    for index, module in enumerate(modules):
        with card_columns[index % 2]:

            st.markdown(f"""
            <div class="module-card">
                <div class="module-icon">{module["icon"]}</div>
                <div class="module-title">{module["title"]}</div>
                <div class="module-description">
                    {module["description"]}
                </div>
                <div class="module-tag">{module["tag"]}</div>
            </div>
            """, unsafe_allow_html=True)

            if st.button(
                "Бөлімді ашу →",
                key=f"open_{index}",
                width="stretch"
            ):
                st.session_state.nova_page = module["page"]
                st.rerun()

    # --------------------------------------------------
    # СОҢҒЫ ТЕКСЕРУЛЕР
    # --------------------------------------------------

    st.markdown(
        '<div class="section-heading">Соңғы тексерулер</div>',
        unsafe_allow_html=True
    )

    if not cases:
        st.info(
            "Әзірге тексерулер жоқ. Алғашқы талдауды бастау үшін "
            "жоғарыдағы құралдардың бірін таңдаңыз."
        )
    else:
        for case in cases[:5]:
            risk = case.get("risk", "UNKNOWN")
            risk_class = {
                "HIGH": "risk-high",
                "MEDIUM": "risk-medium",
                "LOW": "risk-low",
            }.get(risk, "")

            risk_label = {
                "HIGH": "ЖОҒАРЫ",
                "MEDIUM": "ОРТАША",
                "LOW": "ТӨМЕН",
            }.get(risk, "БЕЛГІСІЗ")

            st.markdown(f"""
            <div class="recent-item">
                <b>{case.get("category", "Талдау")}</b>
                &nbsp; · &nbsp;
                {case.get("target", "")[:75]}
                <span style="float:right" class="{risk_class}">
                    {risk_label} · {case.get("score", 0)}%
                </span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        text-align:center;
        color:#7189a9;
        font-size:11px;
        margin-top:45px;
        letter-spacing:1px;">
        NØVA AI SECURITY INTELLIGENCE · 2026
    </div>
    """, unsafe_allow_html=True)
