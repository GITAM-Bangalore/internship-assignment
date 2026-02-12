import json
import os
from sklearn.metrics import accuracy_score
import joblib
import pandas as pd

def compute_metrics(data_dir="data", model_path="model.joblib"):
    df = pd.read_csv(os.path.join(data_dir, "data.csv"))
    X = df.drop(columns=["label"])
    y = df["label"]
    model = joblib.load(model_path)
    preds = model.predict(X)
    acc = accuracy_score(y, preds)
    return {"accuracy": float(acc)}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data")
    parser.add_argument("--model", default="model.joblib")
    parser.add_argument("--out", default="score.json")
    args = parser.parse_args()
    metrics = compute_metrics(args.data, args.model)
    # basic scoring aggregation following default rubric (only auto part here)
    auto_score = metrics.get("accuracy", 0.0) * 100.0
    scorecard = {
        "auto_metrics": metrics,
        "auto_score_percent": auto_score,
        "weights": {"automated":50, "code_quality":10, "writeup":20, "reviewer":20},
        "final_auto_component": auto_score * 0.5
    }
    with open(args.out, "w") as f:
        json.dump(scorecard, f, indent=2)
    print("Wrote", args.out)
