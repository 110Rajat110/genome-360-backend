from sklearn.datasets import make_classification
import pandas as pd, os

def generate_csv(csv_path: str, n=300):
    X, y = make_classification(
        n_samples=n,
        n_features=10,
        n_informative=8,
        random_state=42
    )
    df = pd.DataFrame(X, columns=[f"f{i}" for i in range(10)])
    df["target"] = y
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    df.to_csv(csv_path, index=False)


