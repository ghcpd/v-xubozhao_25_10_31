import unittest
from pathlib import Path

import requests
from flask import Flask
from jinja2 import Template
from urllib3.util import Retry

try:  # Optional heavy dependencies (wheels unavailable on some CI images)
    import numpy as np
except Exception as exc:  # pragma: no cover - exercised only in constrained envs
    np = None
    NUMPY_ERROR = exc
else:
    NUMPY_ERROR = None

try:
    import pandas as pd
except Exception as exc:  # pragma: no cover
    pd = None
    PANDAS_ERROR = exc
else:
    PANDAS_ERROR = None

try:
    from sklearn.linear_model import LinearRegression
except Exception as exc:  # pragma: no cover
    LinearRegression = None
    SKLEARN_ERROR = exc
else:
    SKLEARN_ERROR = None

try:
    from sqlalchemy import create_engine, text
except Exception as exc:  # pragma: no cover
    create_engine = text = None
    SQLALCHEMY_ERROR = exc
else:
    SQLALCHEMY_ERROR = None


DATA_PATH = Path(__file__).parent / "data" / "sample_data.csv"


class DependencySmokeTest(unittest.TestCase):
    @unittest.skipIf(
        NUMPY_ERROR is not None or PANDAS_ERROR is not None or SKLEARN_ERROR is not None,
        f"numeric stack unavailable: numpy={NUMPY_ERROR}, pandas={PANDAS_ERROR}, sklearn={SKLEARN_ERROR}",
    )
    def test_numeric_pipeline(self):
        df = pd.read_csv(DATA_PATH)
        self.assertEqual(len(df), 5)

        features = df[["feature_1", "feature_2"]].to_numpy(dtype=np.float64)
        target = df["target"].to_numpy(dtype=np.float64)

        model = LinearRegression().fit(features, target)
        r_squared = model.score(features, target)
        self.assertGreater(r_squared, 0.99)
        self.assertEqual(model.coef_.shape, (2,))

    def test_requests_stack(self):
        req = requests.Request("GET", "https://example.com", params={"q": "demo"})
        prepared = req.prepare()
        self.assertIn("q=demo", prepared.url)

        retry = Retry(total=2, backoff_factor=0.1)
        self.assertEqual(retry.total, 2)

    def test_flask_and_jinja2(self):
        app = Flask(__name__)

        @app.get("/")
        def home():
            payload = {"message": Template("Hello {{ user }}!").render(user="tester")}
            return payload

        with app.test_client() as client:
            response = client.get("/")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.get_json()["message"], "Hello tester!")

    @unittest.skipIf(
        SQLALCHEMY_ERROR is not None,
        f"SQLAlchemy unavailable: {SQLALCHEMY_ERROR}",
    )
    def test_sqlalchemy_in_memory_database(self):
        engine = create_engine("sqlite+pysqlite:///:memory:", future=True)
        with engine.begin() as conn:
            conn.execute(text("CREATE TABLE items (id INTEGER PRIMARY KEY, value TEXT NOT NULL)"))
            conn.execute(text("INSERT INTO items (value) VALUES (:value)"), [{"value": "alpha"}, {"value": "beta"}])
            count = conn.execute(text("SELECT COUNT(*) FROM items")).scalar_one()
        self.assertEqual(count, 2)


if __name__ == "__main__":
    unittest.main()
