import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv("student_data.csv")

X = data.drop("burnout_label", axis=1)
y = LabelEncoder().fit_transform(data["burnout_label"])

scaler = StandardScaler()
X = scaler.fit_transform(X)

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, "models/burnout_model.pkl")
joblib.dump(scaler, "models/scaler.pkl")

print("Model trained & saved")