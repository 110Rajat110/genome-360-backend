import joblib, pandas as pd, os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from app.core.config import settings
from app.ml.dummy_data import generate_csv

def main():
    csv_path = settings.DATA_PATH
    if not os.path.exists(csv_path):
        generate_csv(csv_path, n=500)

    df = pd.read_csv(csv_path)
    X = df.drop("target", axis=1)
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=0
    )

    model = RandomForestClassifier(n_estimators=200, random_state=0)
    model.fit(X_train, y_train)
    print("Train accuracy:", model.score(X_train, y_train))

    feat_example = X.iloc[0].to_dict()
    os.makedirs("data", exist_ok=True)
    joblib.dump((model, feat_example), settings.MODEL_PATH)
    print("Saved model to:", settings.MODEL_PATH)

if __name__ == "__main__":
    main()
