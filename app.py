import streamlit as st
from datetime import datetime, time

# Ustawienia strony
st.set_page_config(page_title='Szkolny Asystent Dzwonkow', page_icon='bell', layout='centered')

# Naglowek aplikacji
st.title('🔔 Szkolny Asystent Dzwonków')
st.subheader('Dowiedz się szybko, kiedy kończy się lekcja lub ile trwa przerwa!')

# Slownik z godzinami lekcji (typ datetime.time dla łatwiejszych obliczeń)
plan_lekcji = {
    1: (time(8, 0), time(8, 45)),
    2: (time(8, 55), time(9, 40)),
    3: (time(9, 50), time(10, 35)),
    4: (time(10, 45), time(11, 30)),
    5: (time(11, 40), time(12, 25)),
    6: (time(12, 45), time(13, 30)),
    7: (time(13, 45), time(14, 30)),
    8: (time(14, 35), time(15, 20))
}

# --- Sekcja dynamicznego licznika czasu ---
now = datetime.now().time() # Pobranie aktualnego czasu serwera

# Pomocnicza funkcja obliczania różnicy czasu w minutach
def roznica_minut(t1, t2):
    datetime1 = datetime.combine(datetime.today(), t1)
    datetime2 = datetime.combine(datetime.today(), t2)
    diff = datetime2 - datetime1
    return int(diff.total_seconds() / 60)

status_text = ""

# Wykrywanie stanu lekcji / przerw
if now < plan_lekcji[1][0]:
    do_startu = roznica_minut(now, plan_lekcji[1][0])
    status_text = f"⏳ Lekcje jeszcze się nie rozpoczęły. Pierwsza lekcja zaczyna się za **{do_startu} min** (o 08:00)."
elif now > plan_lekcji[8][1]:
    status_text = "🎉 Wszystkie lekcje na dziś już się zakończyły! Odpoczywaj!"
else:
    # Sprawdzanie czy aktualnie trwa lekcja czy przerwa
    w_trakcie_lekcji = False
    for lekcja, (start, koniec) in plan_lekcji.items():
        if start <= now <= koniec:
            pozostalo = roznica_minut(now, koniec)
            status_text = f"📖 Trwa właśnie **{lekcja}. lekcja**. Do dzwonka na przerwę zostało: **{pozostalo} min** (koniec o {koniec.strftime('%H:%M')})."
            w_trakcie_lekcji = True
            break
    
    # Jeśli nie trwa lekcja, to trwa przerwa
    if not w_trakcie_lekcji:
        for lekcja in range(1, 8):
            koniec_poprzedniej = plan_lekcji[lekcja][1]
            start_nastepnej = plan_lekcji[lekcja+1][0]
            if koniec_poprzedniej <= now <= start_nastepnej:
                pozostalo_przerwy = roznica_minut(now, start_nastepnej)
                status_text = f"☕ Trwa właśnie przerwa po {lekcja}. lekcji. Do kolejnej lekcji zostało: **{pozostalo_przerwy} min** (start o {start_nastepnej.strftime('%H:%M')})."
                break

# Wyświetlenie paska stanu na żywo
st.info(status_text)

# Inicjalizacja historii chatu w sesji Streamlit
if 'messages' not in st.session_state:
    st.session_state.messages = [
        {'role': 'assistant', 'content': 'Cześć! Jestem Twoim szkolnym pomocnikiem. Kliknij jeden z przycisków poniżej lub napisz do mnie pytanie!'}
    ]

# Szybkie przyciski pomocy
col1, col2, col3 = st.columns(3)
with col1:
    if st.button('Pokaż rozkład lekcji', use_container_width=True):
        rozklad = '**Oto pełny rozkład dzwonków:**\n\n' + '\n'.join([f'* Lekcja {l}: {s.strftime("%H:%M")} - {k.strftime("%H:%M")}' for l, (s, k) in plan_lekcji.items()])
        st.session_state.messages.append({'role': 'user', 'content': 'Pokaż rozkład lekcji'})
        st.session_state.messages.append({'role': 'assistant', 'content': rozklad})
with col2:
    if st.button('Kiedy są przerwy?', use_container_width=True):
        przerwy = '**Oto lista przerw między lekcjami:**\n* Po 1. lekcji: 08:45 - 08:55 (10 min)\n* Po 2. lekcji: 09:40 - 09:50 (10 min)\n* Po 3. lekcji: 10:35 - 10:45 (10 min)\n* Po 4. lekcji: 11:30 - 11:40 (10 min)\n* Po 5. lekcji (długa przerwa): 12:25 - 12:45 (20 min)\n* Po 6. lekcji: 13:30 - 13:45 (15 min)\n* Po 7. lekcji: 14:30 - 14:35 (5 min)'
        st.session_state.messages.append({'role': 'user', 'content': 'Kiedy są przerwy?'})
        st.session_state.messages.append({'role': 'assistant', 'content': przerwy})
with col3:
    if st.button('🗑️ Wyczyść czat', use_container_width=True):
        st.session_state.messages = [
            {'role': 'assistant', 'content': 'Cześć! Jestem Twoim szkolnym pomocnikiem. Kliknij jeden z przycisków poniżej lub napisz do mnie pytanie!'}
        ]
        st.rerun()

# Wyswietlanie historii chatu
for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

# Obsluga nowego pytania od uzytkownika
if prompt := st.chat_input('Wpisz pytanie (np. lekcja 3)...'):
    with st.chat_message('user'):
        st.markdown(prompt)
    st.session_state.messages.append({'role': 'user', 'content': prompt})

    # Logika odpowiedzi bota
    zapytanie_clean = prompt.strip().lower()
    bot_response = ''
    found_lesson = False

    for lekcja, (start, koniec) in plan_lekcji.items():
        s_str = start.strftime("%H:%M")
        k_str = koniec.strftime("%H:%M")
        if str(lekcja) in zapytanie_clean and ('lekcja' in zapytanie_clean or 'lekcji' in zapytanie_clean or len(zapytanie_clean.strip()) == 1):
            bot_response = f'Lekcja **{lekcja}** trwa od **{s_str}** do **{k_str}**.'
            found_lesson = True
            break

    if not found_lesson:
        if 'przerw' in zapytanie_clean:
            bot_response = '**Oto lista przerw między lekcjami:**\n* Po 1. lekcji: 08:45 - 08:55 (10 min)\n* Po 2. lekcji: 09:40 - 09:50 (10 min)\n* Po 3. lekcji: 10:35 - 10:45 (10 min)\n* Po 4. lekcji: 11:30 - 11:40 (10 min)\n* Po 5. lekcji (długa przerwa): 12:25 - 12:45 (20 min)\n* Po 6. lekcji: 13:30 - 13:45 (15 min)\n* Po 7. lekcji: 14:30 - 14:35 (5 min)'
        elif 'lekcj' in zapytanie_clean or 'godzin' in zapytanie_clean or 'dzwon' in zapytanie_clean:
            bot_response = '**Oto pełny rozkład dzwonków:**\n\n' + '\n'.join([f'* Lekcja {l}: {start.strftime("%H:%M")} - {koniec.strftime("%H:%M")}' for l, (start, koniec) in plan_lekcji.items()])
        else:
            bot_response = "Nie do końca zrozumiałem. Spróbuj zapytać np.: 'kiedy jest lekcja 5?' lub 'kiedy są przerwy?'."

    with st.chat_message('assistant'):
        st.markdown(bot_response)
    st.session_state.messages.append({'role': 'assistant', 'content': bot_response})
