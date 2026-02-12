import os
import json
from src.model import train_and_evaluate


def test_train_runs(tmp_path):
    # copy sample data into tmp path
    data_dir = os.path.join(os.path.dirname(__file__), "data_sample")
    out_dir = tmp_path
n    metrics = train_and_evaluate(data_dir, model_out=os.path.join(out_dir, "model.joblib"))
    assert "accuracy" in metrics
    assert isinstance(metrics["accuracy"], float)
