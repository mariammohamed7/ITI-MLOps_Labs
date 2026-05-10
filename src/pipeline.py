import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from src.data_loader import load_data
from src.preprocessing import build_preprocessor
from src.train import get_models
from src.evaluate import evaluate


def run():
    print("Loading data...")
    df = load_data("data/raw/train.csv")

    X = df[["Pclass", "Sex", "Age", "Fare", "Embarked"]]
    y = df["Survived"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    preprocessor = build_preprocessor()
    models = get_models()

    best_score = 0
    best_model = None

    for name, model in models.items():
        pipe = Pipeline([
            ("preprocessing", preprocessor),
            ("model", model)
        ])

        pipe.fit(X_train, y_train)
        score = evaluate(pipe, X_test, y_test)

        print(f"{name}: {score}")

        if score > best_score:
            best_score = score
            best_model = pipe

    os.makedirs("models", exist_ok=True)
    joblib.dump(best_model, "models/best_model.pkl")

    print("Best model saved!")


if __name__ == "__main__":
    run()