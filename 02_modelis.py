"""Apmāca vienu klasifikatoru ienākumu kategorijas prognozēšanai."""
import csv
import sys
from pathlib import Path

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "tirs.csv"
TARGET = "income"
NUMERIC = ["age", "fnlwgt", "education_num", "capital_gain", "capital_loss", "hours_per_week"]


def main():
    # UTF-8 izvade ļauj konsolē parādīt latviešu burtus arī Windows terminālī.
    sys.stdout.reconfigure(encoding="utf-8")
    # CSV galvene pasaka, kuras kolonnas izmantot par pazīmēm un ko modelim jāprognozē.
    with DATA_PATH.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    feature_names = [name for name in rows[0] if name != TARGET]
    categorical = [feature_names.index(name) for name in feature_names if name not in NUMERIC]
    X = [[int(row[name]) if name in NUMERIC else row[name] for name in feature_names] for row in rows]
    y = [row[TARGET] for row in rows]
    row_ids = np.arange(len(y))

    # Stratifikācija saglabā ienākumu klašu proporcijas abās daļās un 20% atstāj godīgai pārbaudei.
    X_train, X_test, y_train, y_test, id_train, id_test = train_test_split(
        X, y, row_ids, test_size=0.2, random_state=42, stratify=y
    )

    # Kategorijas pārvēršu skaitliskās indikatoru kolonnās, lai koku modelis tās varētu izmantot.
    encoder = ColumnTransformer(
        [("kategorijas", OneHotEncoder(handle_unknown="ignore"), categorical)],
        remainder="passthrough",
    )
    model = Pipeline([
        ("kodetajs", encoder),
        ("klasifikators", RandomForestClassifier(
            n_estimators=120, max_depth=18, min_samples_leaf=3,
            class_weight="balanced", random_state=42, n_jobs=-1,
        )),
    ])

    # Random Forest apvieno daudzu lēmumu koku balsojumus ienākumu klases noteikšanai.
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    # Bāzes līnija katram testa piemēram paredz tikai biežāko treniņa kopas klasi.
    majority = max(set(y_train), key=y_train.count)
    baseline = accuracy_score(y_test, [majority] * len(y_test))
    accuracy = accuracy_score(y_test, predictions)
    print(f"Testa precizitāte: {accuracy:.4f} ({accuracy:.1%})")
    print(f"Bāzes līnija ({majority} vienmēr): {baseline:.4f} ({baseline:.1%})")
    # Tā kā klases ir nevienādas un svari palielina mazākuma klases ietekmi, atsevišķi parādu >50K precizitāti un pilnību.
    positive_precision = precision_score(y_test, predictions, pos_label=">50K")
    positive_recall = recall_score(y_test, predictions, pos_label=">50K")
    print(f"Klasei >50K — precizitāte: {positive_precision:.1%}; pilnība: {positive_recall:.1%}")

    # Pazīmes nozīmīgumu summēju katrai sākotnējai kolonnai pēc tās one-hot kategoriju sadalījumiem.
    encoded_names = model.named_steps["kodetajs"].get_feature_names_out()
    importances = model.named_steps["klasifikators"].feature_importances_
    grouped = {name: 0.0 for name in feature_names}
    for encoded_name, importance in zip(encoded_names, importances):
        if encoded_name.startswith("kategorijas__"):
            index = int(encoded_name.split("__x", 1)[1].split("_", 1)[0])
        else:
            index = int(encoded_name.split("__x", 1)[1])
        grouped[feature_names[index]] += float(importance)
    top_two = sorted(grouped.items(), key=lambda item: item[1], reverse=True)[:2]
    print("Divas svarīgākās kolonnas:")
    for name, importance in top_two:
        print(f"  {name}: {importance:.4f}")

    # Vienu kļūdainu testa gadījumu izdrukāju kopā ar avota rindu, lai kļūdu var pārbaudīt.
    wrong = next((i for i, (actual, predicted) in enumerate(zip(y_test, predictions)) if actual != predicted), None)
    if wrong is None:
        print("Kļūdainu testa rindu šajā dalījumā nebija.")
    else:
        source_index = int(id_test[wrong])
        print(f"Pirmā kļūdainā tīrā CSV datu rinda (0-bāzēts indekss): {source_index}")
        print(f"  Faktiskā klase: {y_test[wrong]}; prognoze: {predictions[wrong]}")
        print(f"  Pazīmes: {dict(zip(feature_names, X_test[wrong]))}")


if __name__ == "__main__":
    main()
