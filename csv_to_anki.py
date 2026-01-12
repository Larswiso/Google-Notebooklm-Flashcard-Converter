import csv
import genanki
import random

NAME = "2_Mathe diskreten Mathematik Zahlentheorie und Kombinatorik"






CSV_DATEI = r"C:\Users\...\Downloads\flashcards (5).csv"
AUSGABE = fr"E:\...\anki_datein\{NAME}.apkg"



import re

def konvertiere_latex(text: str) -> str:
    """
    Konvertiert LaTeX aus $...$ und $$...$$
    in Anki-kompatibles MathJax:
    $$...$$ -> \\[...\\]
    $...$   -> \\(...\\)
    """

    # 1. Block-Mathe zuerst (wichtig!)
    text = re.sub(
        r"\$\$(.+?)\$\$",
        r"\\[\1\\]",
        text,
        flags=re.DOTALL
    )

    # 2. Inline-Mathe
    text = re.sub(
        r"\$(.+?)\$",
        r"\\(\1\\)",
        text
    )

    return text


DECK_ID = random.randrange(1 << 30, 1 << 31)
MODEL_ID = 1607392319

# Anki-Modell
model = genanki.Model(
    MODEL_ID,
    NAME,
    fields=[
        {"name": "Frage"},
        {"name": "Antwort"},
    ],
    templates=[
        {
            "name": "Standard",
            "qfmt": "<h3>{{Frage}}</h3>",
            "afmt": "{{FrontSide}}<hr><h3> </h3>{{Antwort}}",
        }
    ],
)

deck = genanki.Deck(
    DECK_ID,
    NAME
)

# CSV einlesen
with open(CSV_DATEI, newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        if len(row) < 2:
            continue

        frage = konvertiere_latex(row[0])
        antwort = konvertiere_latex(row[1])

        note = genanki.Note(
            model=model,
            fields=[frage, antwort]
        )
        deck.add_note(note)

# Deck speichern
genanki.Package(deck).write_to_file(AUSGABE)

print(f"✅ Fertig! Anki-Deck erstellt: {AUSGABE}")
