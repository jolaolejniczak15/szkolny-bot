import ipywidgets as widgets
from IPython.display import display, HTML, clear_output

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

# Elementy interfejsu graficznego
output = widgets.Output()
text_input = widgets.Text(
    value='',
    placeholder='Wpisz pytanie (np. lekcja 3, przerwy)...',
    description='Zapytaj bota:',
    disabled=False,
    style={'description_width': 'initial'},
    layout=widgets.Layout(width='60%')
)

button_send = widgets.Button(
    description='Zapytaj',
    button_style='success',
    tooltip='Kliknij, aby wysłać',
    icon='paper-plane'
)

button_clear = widgets.Button(
    description='Wyczyść czat',
    button_style='warning',
    tooltip='Kliknij, aby wyczyścić historię',
    icon='trash'
)

# Szybkie przyciski pomocy
btn_lessons = widgets.Button(description='Pokaż wszystkie lekcje', button_style='info')
btn_breaks = widgets.Button(description='Pokaż wszystkie przerwy', button_style='info')

# Funkcja obsługująca logikę bota
def odpowiedz_bota(zapytanie):
    zapytanie_clean = zapytanie.strip().lower()
    if not zapytanie_clean:
        return ""

    response_html = f"<div style='margin-bottom: 10px;'><b>Ty:</b> {zapytanie}</div>"
    bot_text = ""

    # Szukanie informacji o konkretnej lekcji
    found_lesson = False
    for lekcja, (start, koniec) in plan_lekcji.items():
        if str(lekcja) in zapytanie_clean and ("lekcja" in zapytanie_clean or "lekcji" in zapytanie_clean or len(zapytanie_clean.strip()) == 1):
            bot_text = f"Lekcja {lekcja} trwa od <b>{start}</b> do <b>{koniec}</b>."
            found_lesson = True
            break

    if not found_lesson:
        if "przerw" in zapytanie_clean:
            bot_text = """<b>Oto lista przerw między lekcjami:</b><br>
            <ul>
                <li>Po 1. lekcji: 08:45 - 08:55 (10 min)</li>
                <li>Po 2. lekcji: 09:40 - 09:50 (10 min)</li>
                <li>Po 3. lekcji: 10:35 - 10:45 (10 min)</li>
                <li>Po 4. lekcji: 11:30 - 11:40 (10 min)</li>
                <li>Po 5. lekcji (długa przerwa): 12:25 - 12:45 (20 min)</li>
                <li>Po 6. lekcji: 13:30 - 13:45 (15 min)</li>
                <li>Po 7. lekcji: 14:30 - 14:35 (5 min)</li>
            </ul>"""
        elif "lekcj" in zapytanie_clean or "godzin" in zapytanie_clean or "dzwon" in zapytanie_clean:
            bot_text = "<b>Oto pełny rozkład dzwonków:</b><br><ul>"
            for lekcja, (start, koniec) in plan_lekcji.items():
                bot_text += f"<li>Lekcja {lekcja}: {start} - {koniec}</li>"
            bot_text += "</ul>"
        else:
            bot_text = "Nie do końca zrozumiałem. Zapytaj np. <i>'kiedy jest lekcja 3?'</i> lub <i>'kiedy są przerwy?'</i>."

    response_html += f"<div style='background-color: #f1f3f4; padding: 10px; border-radius: 5px; margin-bottom: 15px;'><b>Bot:</b> {bot_text}</div>"
    return response_html

# Obsługa zdarzeń przycisków
def on_send_clicked(b):
    pytanie = text_input.value
    if pytanie.strip() != "":
        with output:
            display(HTML(odpowiedz_bota(pytanie)))
        text_input.value = ""

def on_clear_clicked(b):
    with output:
        clear_output()

def on_lessons_clicked(b):
    with output:
        display(HTML(odpowiedz_bota("rozpiska lekcji")))

def on_breaks_clicked(b):
    with output:
        display(HTML(odpowiedz_bota("przerwy")))

# Podpięcie funkcji pod zdarzenia
button_send.on_click(on_send_clicked)
text_input.on_submit(on_send_clicked)
button_clear.on_click(on_clear_clicked)
btn_lessons.on_click(on_lessons_clicked)
btn_breaks.on_click(on_breaks_clicked)

# Układ interfejsu (poprawny nagłówek jako widżet HTML)
header = widgets.HTML("""<div style='background-color: #4285F4; color: white; padding: 15px; border-radius: 8px; font-family: sans-serif; margin-bottom: 15px;'>
    <h3 style='margin: 0;'>Szkolny Asystent Dzwonków</h3>
    <p style='margin: 5px 0 0 0; font-size: 14px;'>Zadaj pytanie poniżej lub użyj szybkich przycisków pomagających w nawigacji.</p>
</div>""")

quick_buttons = widgets.HBox([btn_lessons, btn_breaks])
input_row = widgets.HBox([text_input, button_send, button_clear])
layout_container = widgets.VBox([header, quick_buttons, input_row, output])

# Wyświetlenie interfejsu graficznego
display(layout_container)
