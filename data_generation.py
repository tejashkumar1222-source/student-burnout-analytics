import pandas as pd
import numpy as np

np.random.seed(42)

data = pd.DataFrame({
    "lms_logins": np.random.randint(5, 50, 300),
    "submission_delay": np.random.randint(0, 10, 300),
    "attendance_rate": np.random.uniform(60, 100, 300),
    "sentiment_score": np.random.uniform(-1, 1, 300),
    "activity_variance": np.random.uniform(0, 1, 300),
    "missed_classes": np.random.randint(0, 10, 300),
    "late_submissions": np.random.randint(0, 5, 300),
    "weekly_activity_drop": np.random.uniform(0, 50, 300),
    "stress_index": np.random.uniform(0, 1, 300)
})

def burnout_label(row):
    score = (
        row["submission_delay"] * 2 +
        row["missed_classes"] * 3 +
        row["late_submissions"] * 4 +
        row["weekly_activity_drop"] * 0.5 +
        row["stress_index"] * 20 +
        (100 - row["attendance_rate"]) * 0.5
    )

    if score < 30:
        return "Low"
    elif score < 60:
        return "Medium"
    else:
        return "High"

data["burnout_label"] = data.apply(burnout_label, axis=1)
data.to_csv("student_data.csv", index=False)

print("Dataset created")