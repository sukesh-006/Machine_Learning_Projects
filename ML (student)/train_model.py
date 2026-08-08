import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Load dataset
df = pd.read_csv('student_scores.csv')
X = df[['Hours']]
y = df['Scores']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, 'score_model.pkl')
print("✅ Model trained and saved as score_model.pkl")
