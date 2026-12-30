from pathlib import Path

import joblib
from sklearn.datasets import load_iris
{% if cookiecutter.model == "random_forest" %}
from sklearn.ensemble import RandomForestClassifier
{% else %}
from sklearn.linear_model import LogisticRegression
{% endif %}
from sklearn.model_selection import train_test_split

MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "model.joblib"


def main() -> None:
    X, y = load_iris(return_X_y=True)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
{% if cookiecutter.model == "random_forest" %}
    model = RandomForestClassifier(random_state=42)
{% else %}
    model = LogisticRegression(max_iter=1000)
{% endif %}
    model.fit(X_train, y_train)
    print(f"Akurasi: {model.score(X_test, y_test):.3f}")
    joblib.dump(model, MODEL_PATH)


if __name__ == "__main__":
    main()