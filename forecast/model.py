from sklearn.linear_model import LogisticRegressionCV
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import numpy as np
import pandas as pd

class ForecastModel:
    def __init__(self, df: pd.DataFrame, choice:str):
        self.df = df
        self.y = df["trend_label"]
        # I don't want the actual prices to disturb the label
        if choice == "Crypto":
            self.X = df.drop(columns=["trend_label", "price"]).fillna(0)
        else:
            self.X = df.drop(columns=["trend_label", "Open", "Close", "High", "Low"]).fillna(0)
        self.model = Pipeline([
            ("scaler", StandardScaler()),
            ("enet", LogisticRegressionCV(
                multi_class="multinomial",
                cv=5,
                random_state=42,
                max_iter=10000
            ))
        ])

    def train_model(self):
        X, y = self.X, self.y
        model = self.model
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, shuffle=False)
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        self.evaluate(y_test, y_pred)


    def predict(self, X_future: pd.DataFrame):
        return self.model.predict(X_future.fillna(0))
    
    def evaluate(self, y_true, y_pred):
        acc = accuracy_score(y_true, y_pred)
        print(f"Accuracy: {acc:.4f}")
        print("Classification Report:")
        print(classification_report(y_true, y_pred))
        print("Confusion Matrix:")
        print(confusion_matrix(y_true, y_pred))