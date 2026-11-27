"""Sakārto UCI Adult izejas failu, saglabājot oriģinālu nemainītu."""
import csv
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RAW_PATH = ROOT / "dati" / "adult.data"
OUTPUT_PATH = ROOT / "tirs.csv"
COLUMNS = [
    "age", "workclass", "fnlwgt", "education", "education_num",
    "marital_status", "occupation", "relationship", "race", "sex",
    "capital_gain", "capital_loss", "hours_per_week", "native_country", "income",
]


def main():
    # UTF-8 izvade ļauj konsolē parādīt latviešu burtus arī Windows terminālī.
    sys.stdout.reconfigure(encoding="utf-8")
    # UCI failam nav galvenes rindas, tāpēc kolonnu nosaukumus pievienoju pēc avota apraksta.
    with RAW_PATH.open(encoding="utf-8") as source:
        raw_rows = list(csv.reader(source, skipinitialspace=True))
    rows_before = len(raw_rows)

    # Tukšās rindas nav novērojumi, tāpēc tās izmetu un uzskaitu atsevišķi.
    nonempty_rows = [row for row in raw_rows if row and any(cell.strip() for cell in row)]
    dropped_empty = len(raw_rows) - len(nonempty_rows)

    # Atstarpes ap kategorijām Adult failā ir formatējums, tāpēc tās noņemu pirms salīdzināšanas.
    normalized_rows = [[cell.strip() for cell in row] for row in nonempty_rows]

    # Pilnīgi vienādas novērojumu rindas dublētu piemēru dēļ izņemu, atstājot pirmo.
    unique_rows = []
    seen = set()
    for row in normalized_rows:
        key = tuple(row)
        if key not in seen:
            seen.add(key)
            unique_rows.append(row)
    dropped_duplicates = len(normalized_rows) - len(unique_rows)

    # Adult trūkstošās kategorijas apzīmē ar ?, tāpēc aizstāju šo marķieri ar skaidru kategoriju.
    cleaned_rows = [["Nezināms" if cell == "?" else cell for cell in row] for row in unique_rows]

    # Šis pārbaudes solis neļauj klusi saglabāt neatbilstošu rindu, jo visiem ierakstiem jābūt 15 laukiem.
    valid_rows = [row for row in cleaned_rows if len(row) == len(COLUMNS)]
    dropped_bad_width = len(cleaned_rows) - len(valid_rows)

    # CSV formātu ar galveni un UTF-8 izvēlos, lai modelēšanas skripts var droši nolasīt laukus pēc vārda.
    with OUTPUT_PATH.open("w", newline="", encoding="utf-8") as target:
        writer = csv.writer(target)
        writer.writerow(COLUMNS)
        writer.writerows(valid_rows)

    print(f"Rindas sākumā: {rows_before}")
    print(f"Rindas beigās: {len(valid_rows)}")
    print(f"Izmestās tukšās rindas: {dropped_empty}")
    print(f"Izmestie dublikāti: {dropped_duplicates}")
    print(f"Izmestās nepareiza lauku skaita rindas: {dropped_bad_width}")
    print("Trūkstošais marķieris '?' aizstāts ar kategoriju 'Nezināms'; šīs rindas netika izmestas.")


if __name__ == "__main__":
    main()
