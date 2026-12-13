
import streamlit as st

from src.ui import page_header, section_title


QUESTIONS = [
    {
        "question": "Белгісіз адам банк қызметкерімін деп, SMS-код сұрады. Не істейсіз?",
        "options": [
            "Кодты бірден жіберемін",
            "Кодты ешкімге бермеймін",
            "Банк картамның нөмірін жіберемін"
        ],
        "answer": 1,
        "explanation": "Бір реттік SMS-код пен құпиясөзді ешкімге беруге болмайды."
    },
    {
        "question": "Белгісіз сілтемеден сыйлық ұтып алдыңыз деген хабарлама келді. Не істейсіз?",
        "options": [
            "Сілтемені бірден ашамын",
            "Жеке деректерімді енгіземін",
            "Сілтемені тексеріп, ресми дереккөзге жүгінемін"
        ],
        "answer": 2,
        "explanation": "Жалған сыйлық хабарламалары фишинг тәсілі болуы мүмкін."
    },
    {
        "question": "Қоғамдық Wi-Fi желісінде қандай әрекет қауіпті?",
        "options": [
            "Банк аккаунтына қорғалмаған желі арқылы кіру",
            "Жалпыға қолжетімді ақпарат оқу",
            "Қажетсіз желіден ажыратылу"
        ],
        "answer": 0,
        "explanation": "Қорғалмаған желілерде құпия ақпараттың таралу қаупі бар."
    },
    {
        "question": "Белгісіз USB құрылғысын таптыңыз. Не істеу керек?",
        "options": [
            "Компьютерге қосу",
            "Құрылғыны қауіпсіздік маманына тапсыру",
            "Ішіндегі файлдарды ашу"
        ],
        "answer": 1,
        "explanation": "Белгісіз USB құрылғысында зиянды бағдарламалар болуы мүмкін."
    }
]


def render():
    page_header(
        "NØVA / CYBER ACADEMY",
        "Киберсауаттылық",
        "Цифрлық ортадағы қауіпсіздік біліміңізді интерактивті тапсырмалар арқылы тексеріңіз."
    )

    if "nova_quiz_answers" not in st.session_state:
        st.session_state.nova_quiz_answers = {}

    if "nova_quiz_submitted" not in st.session_state:
        st.session_state.nova_quiz_submitted = False

    section_title(
        "Қауіпсіздік сынағы",
        "Әр сұраққа бір дұрыс жауап таңдаңыз."
    )

    st.progress(
        len(st.session_state.nova_quiz_answers) / len(QUESTIONS)
    )

    for index, question in enumerate(QUESTIONS):
        st.markdown(f"### {index + 1}. {question['question']}")

        selected = st.radio(
            "Жауап нұсқалары",
            question["options"],
            key=f"nova_question_{index}",
            index=None,
            disabled=st.session_state.nova_quiz_submitted,
            label_visibility="collapsed"
        )

        if selected is not None:
            st.session_state.nova_quiz_answers[index] = selected

        if st.session_state.nova_quiz_submitted:
            correct = question["options"][question["answer"]]

            if selected == correct:
                st.success("Дұрыс жауап!")
            else:
                st.error(f"Дұрыс жауап: {correct}")

            st.info(question["explanation"])

        st.markdown("---")

    if not st.session_state.nova_quiz_submitted:
        if st.button(
            "✓  Нәтижені тексеру",
            type="primary",
            width="stretch"
        ):
            if len(st.session_state.nova_quiz_answers) != len(QUESTIONS):
                st.warning("Барлық сұраққа жауап беріңіз.")
            else:
                st.session_state.nova_quiz_submitted = True
                st.rerun()

    else:
        score = sum(
            st.session_state.nova_quiz_answers.get(i)
            == question["options"][question["answer"]]
            for i, question in enumerate(QUESTIONS)
        )

        st.markdown("## Сынақ нәтижесі")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Дұрыс жауаптар", f"{score}/{len(QUESTIONS)}")

        with col2:
            st.metric("Нәтиже", f"{score / len(QUESTIONS) * 100:.0f}%")

        if score == len(QUESTIONS):
            st.success("Керемет! Сіз барлық сұраққа дұрыс жауап бердіңіз.")
        elif score >= 2:
            st.info("Жақсы нәтиже! Біліміңізді әрі қарай жетілдіріңіз.")
        else:
            st.warning("Қауіпсіздік тақырыптарын қайта қарап шығыңыз.")

        if st.button("↻  Сынақты қайта бастау", width="stretch"):
            st.session_state.nova_quiz_answers = {}
            st.session_state.nova_quiz_submitted = False
            st.rerun()
