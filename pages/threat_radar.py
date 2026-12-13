
import random
import streamlit as st

from datetime import datetime

from src.ui import page_header, section_title


SIGNAL_TYPES = [
    ("Күдікті желілік белсенділік", "HIGH"),
    ("Фишингке ұқсас әрекет", "HIGH"),
    ("Белгісіз сілтеме анықталды", "MEDIUM"),
    ("Қалыптан тыс сұраныс", "MEDIUM"),
    ("Тексеруді қажет ететін сигнал", "LOW"),
    ("Күмәнді домен белсенділігі", "HIGH"),
    ("Қауіпсіздік ескертуі", "LOW"),
]

RISK_LABELS = {
    "HIGH": "ЖОҒАРЫ",
    "MEDIUM": "ОРТАША",
    "LOW": "ТӨМЕН",
}

RISK_COLORS = {
    "HIGH": "#ff5578",
    "MEDIUM": "#ffbd59",
    "LOW": "#48dcb0",
}


def create_signals(count=6):
    signals = []

    for _ in range(count):
        title, risk = random.choice(SIGNAL_TYPES)

        signals.append({
            "title": title,
            "risk": risk,
            "time": datetime.now().strftime("%H:%M:%S"),
            "code": f"NVA-{random.randint(1000, 9999)}",
            "source": random.choice([
                "URL талдау модулі",
                "Желілік сигнал симуляторы",
                "Қауіптерді бақылау модулі",
            ])
        })

    return signals


def render():
    page_header(
        "NØVA / THREAT INTELLIGENCE",
        "Қауіптер радары",
        "Киберқауіп сигналдарын визуалды бақылау және зерттеу."
    )

    if "nova_signals" not in st.session_state:
        st.session_state.nova_signals = create_signals(4)

    signals = st.session_state.nova_signals

    high = sum(s["risk"] == "HIGH" for s in signals)
    medium = sum(s["risk"] == "MEDIUM" for s in signals)
    low = sum(s["risk"] == "LOW" for s in signals)

    st.markdown("""
    <style>
    .radar-wrapper {
        display:flex;
        justify-content:center;
        align-items:center;
        padding:25px;
        background:rgba(12, 28, 52, .55);
        border:1px solid rgba(75, 175, 255, .22);
        border-radius:22px;
    }

    .nova-radar {
        width:260px;
        height:260px;
        border-radius:50%;
        position:relative;
        overflow:hidden;
        border:1px solid rgba(65,190,255,.6);
        background:
            repeating-radial-gradient(
                circle,
                transparent 0px,
                transparent 38px,
                rgba(64,190,255,.28) 39px,
                transparent 40px
            ),
            linear-gradient(
                90deg,
                transparent 49.7%,
                rgba(64,190,255,.25) 50%,
                transparent 50.3%
            ),
            linear-gradient(
                0deg,
                transparent 49.7%,
                rgba(64,190,255,.25) 50%,
                transparent 50.3%
            ),
            rgba(8, 27, 50, .9);
        box-shadow:0 0 35px rgba(30,150,255,.17),
                   inset 0 0 30px rgba(30,150,255,.12);
    }

    .radar-sweep {
        position:absolute;
        inset:0;
        border-radius:50%;
        background:conic-gradient(
            from 0deg,
            transparent 0deg,
            rgba(0,180,255,.02) 260deg,
            rgba(0,200,255,.55) 360deg
        );
        animation:nova-sweep 4s linear infinite;
    }

    .radar-center {
        position:absolute;
        width:8px;
        height:8px;
        background:#61e5ff;
        border-radius:50%;
        top:calc(50% - 4px);
        left:calc(50% - 4px);
        box-shadow:0 0 15px #36caff;
    }

    .radar-dot {
        position:absolute;
        width:8px;
        height:8px;
        background:#ff5578;
        border-radius:50%;
        box-shadow:0 0 12px #ff5578;
        animation:dot-pulse 1.5s infinite;
    }

    @keyframes nova-sweep {
        from { transform:rotate(0deg); }
        to { transform:rotate(360deg); }
    }

    @keyframes dot-pulse {
        0%,100% { opacity:1; transform:scale(1); }
        50% { opacity:.35; transform:scale(1.7); }
    }
    </style>

    <div class="radar-wrapper">
        <div class="nova-radar">
            <div class="radar-sweep"></div>
            <div class="radar-center"></div>
            <div class="radar-dot" style="top:24%;left:62%"></div>
            <div class="radar-dot" style="top:68%;left:30%"></div>
            <div class="radar-dot" style="top:42%;left:78%"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "Анимация — демонстрациялық радар. "
        "Ол нақты желілік трафикті бақыламайды."
    )

    st.markdown("")
    section_title("Қауіп сигналдарының статистикасы")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Барлық сигнал", len(signals))
    c2.metric("Жоғары қауіп", high)
    c3.metric("Орташа қауіп", medium)
    c4.metric("Төмен қауіп", low)

    st.markdown("")
    section_title(
        "Сигналдарды жаңарту",
        "Жаңа демонстрациялық сигналдар жиынтығын жасау"
    )

    if st.button(
        "↻  Сигналдарды жаңарту",
        type="primary",
        width="stretch"
    ):
        st.session_state.nova_signals = create_signals(6)
        st.rerun()

    st.markdown("")
    section_title("Анықталған сигналдар")

    for signal in signals:
        color = RISK_COLORS[signal["risk"]]
        label = RISK_LABELS[signal["risk"]]

        st.markdown(
            f"""
            <div class="glass-card fade-in"
                 style="margin-bottom:12px;border-left:3px solid {color};">
                <div style="display:flex;justify-content:space-between;
                            flex-wrap:wrap;gap:10px;">
                    <div>
                        <div style="color:#eaf5ff;font-weight:700;">
                            {signal["title"]}
                        </div>
                        <div style="color:#8ca5c5;font-size:12px;margin-top:8px;">
                            {signal["code"]} · {signal["time"]}
                        </div>
                        <div style="color:#8ca5c5;font-size:12px;">
                            Дереккөзі: {signal["source"]}
                        </div>
                    </div>
                    <div style="color:{color};font-weight:800;">
                        {label} ҚАУІП
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.info(
        "Бұл бөлімдегі сигналдар кездейсоқ жасалған демонстрациялық "
        "деректер. Нақты кибершабуылдарды анықтау жүйесі емес."
    )
