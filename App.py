import streamlit as st
import random

st.set_page_config(page_title="EnglishFlow на Python", page_icon="🇬🇧", layout="centered")

if "words" not in st.session_state:
    st.session_state.words = [
        {"en": "Accomplish", "ru": "Достигать, выполнять", "ex": "She accomplished all her goals.", "learned": False},
        {"en": "Curious", "ru": "Любопытный", "ex": "Children are naturally curious.", "learned": False},
        {"en": "Environment", "ru": "Окружающая среда", "ex": "We must protect the environment.", "learned": False},
        {"en": "Improve", "ru": "Улучшать", "ex": "I want to improve my English.", "learned": False},
        {"en": "Opportunity", "ru": "Возможность", "ex": "This is a great opportunity for you.", "learned": False},
        {"en": "Reliable", "ru": "Надежный", "ex": "He is a very reliable friend.", "learned": False},
    ]

if "card_idx" not in st.session_state:
    st.session_state.card_idx = 0
if "show_translation" not in st.session_state:
    st.session_state.show_translation = False
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0
if "quiz_word" not in st.session_state:
    st.session_state.quiz_word = random.choice(st.session_state.words)

st.title("🇬🇧 EnglishFlow")
learned_count = sum(1 for w in st.session_state.words if w["learned"])
total_words = len(st.session_state.words)
st.progress(learned_count / total_words if total_words else 0)
st.caption(f"Выучено слов: **{learned_count} из {total_words}**")

tab1, tab2, tab3, tab4 = st.tabs(["🗂 Карточки", "🎯 Тест", "📚 Грамматика", "➕ Мой словарь"])

with tab1:
    words = st.session_state.words
    current = words[st.session_state.card_idx]

    with st.container(border=True):
        st.markdown(f"<h2 style='text-align: center;'>{current['en']}</h2>", unsafe_allow_html=True)

        if st.session_state.show_translation:
            st.markdown(
                f"<h3 style='text-align: center; color: #4f46e5;'>{current['ru']}</h3>",
                unsafe_allow_html=True
            )
            if current["ex"]:
                st.markdown(
                    f"<p style='text-align: center; color: gray;'><i>\"{current['ex']}\"</i></p>",
                    unsafe_allow_html=True
                )
        else:
            st.markdown(
                "<p style='text-align: center; color: gray;'>Нажмите кнопку ниже, чтобы увидеть перевод</p>",
                unsafe_allow_html=True
            )

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("⬅️ Назад", use_container_width=True):
            st.session_state.card_idx = (st.session_state.card_idx - 1) % len(words)
            st.session_state.show_translation = False
            st.rerun()
    with col2:
        if st.button("🔄 Перевод", use_container_width=True):
            st.session_state.show_translation = not st.session_state.show_translation
            st.rerun()
    with col3:
        btn_label = "⭐ Выучено" if current["learned"] else "✅ Знаю"
        if st.button(btn_label, use_container_width=True):
            current["learned"] = not current["learned"]
            st.rerun()
    with col4:
        if st.button("Дальше ➡️", use_container_width=True):
            st.session_state.card_idx = (st.session_state.card_idx + 1) % len(words)
            st.session_state.show_translation = False
            st.rerun()

with tab2:
    st.subheader(f"Счет: {st.session_state.quiz_score}")
    q_word = st.session_state.quiz_word
    st.markdown(f"Как переводится слово: **{q_word['en']}**?")

    if "quiz_options" not in st.session_state or st.session_state.get("last_q") != q_word["en"]:
        others = [w["ru"] for w in st.session_state.words if w["en"] != q_word["en"]]
        options = random.sample(others, min(3, len(others))) + [q_word["ru"]]
        random.shuffle(options)
        st.session_state.quiz_options = options
        st.session_state.last_q = q_word["en"]

    answer = st.radio("Выберите вариант:", st.session_state.quiz_options, index=None)

    if st.button("Проверить ответ"):
        if answer == q_word["ru"]:
            st.success("Правильно! 🎉")
            st.session_state.quiz_score += 1
        elif answer is None:
            st.warning("Сначала выберите вариант ответа.")
        else:
            st.error(f"Неверно. Правильный перевод: **{q_word['ru']}**")

    if st.button("Следующее слово ➡️"):
        st.session_state.quiz_word = random.choice(st.session_state.words)
        st.rerun()

with tab3:
    with st.expander("1. Present Simple (Настоящее простое)", expanded=True):
        st.write("Регулярные действия, факты и привычки.")
        st.code("I/You/We/They + V1 | He/She/It + V1 + s(es)")
        st.write("**Пример:** *I study English every day.*")

    with st.expander("2. Present Continuous (Настоящее длительное)"):
        st.write("Действие происходит прямо сейчас.")
        st.code("am / is / are + V-ing")
        st.write("**Пример:** *I am reading a book right now.*")

    with st.expander("3. Past Simple (Прошедшее простое)"):
        st.write("Завершенное действие в прошлом.")
        st.code("V2 (неправильный глагол) или V-ed")
        st.write("**Пример:** *Yesterday I watched a great movie.*")

with tab4:
    with st.form("add_word_form", clear_on_submit=True):
        st.subheader("Добавить новое слово")
        new_en = st.text_input("Слово на английском")
        new_ru = st.text_input("Перевод на русский")
        new_ex = st.text_input("Пример предложения (необязательно)")
        submitted = st.form_submit_button("➕ Добавить")

        if submitted and new_en and new_ru:
            new_item = {
                "en": new_en.strip(),
                "ru": new_ru.strip(),
                "ex": new_ex.strip(),
                "learned": False
            }
            st.session_state.words.insert(0, new_item)
            st.success(f"Слово **{new_en}** добавлено!")
            st.rerun()

    st.divider()
    for i, w in enumerate(st.session_state.words):
        col_text, col_del = st.columns([5, 1])
        status = "✅ " if w["learned"] else ""
        col_text.write(f"{status}**{w['en']}** — {w['ru']}")
        if len(st.session_state.words) > 4:
            if col_del.button("🗑", key=f"del_{i}"):
                st.session_state.words.pop(i)
                st.session_state.card_idx = 0
                st.rerun()
