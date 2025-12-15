# CV Parser

Eenvoudige Python-parser die CV-teksten omzet in gestructureerde data voor gebruik bij een uitzendbureau.

## Installatie en gebruik
1. Zorg dat Python 3.10+ beschikbaar is.
2. Installeer (optioneel) een virtuele omgeving en draai daarna:
   ```bash
   python -m pip install -r requirements.txt  # alleen nodig als je extra afhankelijkheden toevoegt
   ```
3. Voer de parser uit op een tekstbestand:
   ```bash
   python -m cv_parser.parser path/naar/cv.txt --format pretty
   ```
   Met `--format json` krijg je JSON-uitvoer.

## Functionaliteit
- Haalt contactgegevens (naam, e-mail, telefoon) uit vrije tekst.
- Herkent Nederlandstalige en Engelstalige secties zoals Samenvatting, Vaardigheden, Werkervaring, Opleiding, Talen en Certificeringen.
- Zet de gevonden velden om naar een `CandidateProfile` dat als JSON of leesbare tekst kan worden getoond.

## Testen
Draai de unittests met:
```bash
python -m unittest discover
```
