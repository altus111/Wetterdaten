my_pythonProjekt_template

Beschreibung deines Projekts.

## Baumstruktur erstellen
    tree -a -I "__pycache__" > PROJECT_STRUCTURE.txt => Zeile in commandline kopieren. immer unter dem projekt ausführen => cd <projektname>
    -a → alle Dateien anzeigen
    -I "__pycache__" → Cache-Ordner ausschließen
    > PROJECT_STRUCTURE.txt → Ausgabe in Datei schreiben

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
```

## Ausführen

```bash Du musst im Ordner sein, der src enthält
python3 -m src.my_pythonProjekt_template.main
```

## Tests starten

```bash
pytest
```
