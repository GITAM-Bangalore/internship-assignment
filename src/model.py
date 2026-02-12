import joblib
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


def train_and_evaluate(data_path, model_out="model.joblib"):
    df = pd.read_csv(os.path.join(data_path, "data.csv"))
    # Simple placeholder: assumes label column named 'label'
    X = df.drop(columns=["label"]) 
    y = df["label"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    preds = clf.predict(X_test)
    acc = accuracy_score(y_test, preds)
    joblib.dump(clf, model_out)
    return {"accuracy": float(acc)}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data", help="path to data directory")
    parser.add_argument("--out", default="model.joblib", help="model output path")
    args = parser.parse_args()
    metrics = train_and_evaluate(args.data, args.out)
    print(metrics)
