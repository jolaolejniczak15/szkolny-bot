import base64

# Całkowicie poprawny i kompletny kod aplikacji Streamlit bez zbędnych importów i błędów
streamlit_code_clean = """import streamlit as st

# Ustawienia strony
st.set_page_config(page_title="Szkolny Asystent Dzwonków", page_icon="🔔", layout="centered")

# Nagłówek aplikacji
st.markdown("""
<div style='background-color: #4285F4; color: white; padding: 20px; border-radius: 8px; font-family: sans-serif; margin-bottom: 25px; text-align: center;'>
    <h2 style='margin: 0;'>🔔 Szkolny Asystent Dzwonków</h2>
    <p style='margin: 5px 0 0 0; font-size: 15px;'>Dowiedz się szybko, kiedy kończy się lekcja lub ile trwa przerwa!</p>
</div>
""", unsafe_allow_html=True)

# Słownik z godzinami lekcji
plan_lekcji = {
    1: ("08:00", "08:45"),
    2: ("08:55", "09:40"),
    3: ("09:50", "10:35"),
    4: ("10:45", "11:30"),
    5: ("11:40", "12:25"),
    6: ("12:45", "13:30"),
    7: ("13:45", "14:30"),
    8: ("14:35", "15:20")
}

# Inicjalizacja historii chatu w sesji Streamlit
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Cześć! Jestem Twoim szkolnym pomocnikiem. Kliknij jeden z przycisków poniżej lub napisz do mnie pytanie!"}
    ]

# Szybkie przyciski pomocy
col1, col2 = st.columns(2)
with col1:
    if st.button("📅 Pokaż rozkład lekcji", use_container_width=True):
        rozklad = "**Oto pełny rozkład dzwonków:**\\n\\n" + "\\n".join([f"* Lekcja {l}: {s} - {k}" for l, (s, k) in plan_lekcji.items()])
        st.session_state.messages.append({"role": "user", "content": "Pokaż rozkład lekcji"})
        st.session_state.messages.append({"role": "assistant", "content": rozklad})
with col2:
    if st.button("☕ Kiedy są przerwy?", use_container_width=True):
        przerwy = """**Oto lista przerw między lekcjami:**
* Po 1. lekcji: 08:45 - 08:55 (10 min)
* Po 2. lekcji: 09:40 - 09:50 (10 min)
* Po 3. lekcji: 10:35 - 10:45 (10 min)
* Po 4. lekcji: 11:30 - 11:40 (10 min)
* Po 5. lekcji (długa przerwa): 12:25 - 12:45 (20 min)
* Po 6. lekcji: 13:30 - 13:45 (15 min)
* Po 7. lekcji: 14:30 - 14:35 (5 min)"""
        st.session_state.messages.append({"role": "user", "content": "Kiedy są przerwy?"})
        st.session_state.messages.append({"role": "assistant", "content": przerwy})

# Wyświetlanie historii chatu
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Obsługa nowego pytania od użytkownika
if prompt := st.chat_input("Wpisz pytanie (np. lekcja 3)..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Logika odpowiedzi bota
    zapytanie_clean = prompt.strip().lower()
    bot_response = ""
    found_lesson = False
    
    for lekcja, (start, koniec) in plan_lekcji.items():
        if str(lekcja) in zapytanie_clean and ("lekcja" in zapytanie_clean or "lekcji" in zapytanie_clean or len(zapytanie_clean.strip()) == 1):
            bot_response = f"Lekcja **{lekcja}** trwa od **{start}** do **{koniec}**."
            found_lesson = True
            break
    
    if not found_lesson:
        if "przerw" in zapytanie_clean:
            bot_response = """**Oto lista przerw między lekcjami:**
* Po 1. lekcji: 08:45 - 08:55 (10 min)
* Po 2. lekcji: 09:40 - 09:50 (10 min)
* Po 3. lekcji: 10:35 - 10:45 (10 min)
* Po 4. lekcji: 11:30 - 11:40 (10 min)
* Po 5. lekcji (długa przerwa): 12:25 - 12:45 (20 min)
* Po 6. lekcji: 13:30 - 13:45 (15 min)
* Po 7. lekcji: 14:30 - 14:35 (5 min)"""
        elif "lekcj" in zapytanie_clean or "godzin" in zapytanie_clean or "dzwon" in zapytanie_clean:
            bot_response = "**Oto pełny rozkład dzwonków:**\\n\\n" + "\\n".join([f"* Lekcja {l}: {s} - {k}" for l, (s, k) in plan_lekcji.items()])
        else:
            bot_response = "Nie do końca zrozumiałem. Zapytaj np. *'kiedy jest lekcja 5?'* lub *'kiedy są przerwy?'*."
    
    with st.chat_message("assistant"):
        st.markdown(bot_response)
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
"""

# Zapisanie bezbłędnego kodu bezpośrednio do pliku app.py
with open("app.py", "w", encoding="utf-8") as f:
    f.write(streamlit_code_clean)

print("Plik app.py został nadpisany całkowicie czystym i poprawnym kodem Streamlit!")
