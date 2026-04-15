import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report
from sklearn.ensemble import RandomForestClassifier

# Load dataset
df = pd.read_excel("MACHINE HEALTH & MAINTENANCE.xlsx")

# Clean data
df = df.dropna()

# Encode categorical columns
le_plant = LabelEncoder()
le_machine = LabelEncoder()

df['Plant'] = le_plant.fit_transform(df['Plant'])
df['MachineID'] = le_machine.fit_transform(df['MachineID'])

# Features & target
X = df[['Temperature', 'Vibration', 'Pressure',
        'EnergyConsumption', 'ProductionUnits',
        'Plant', 'MachineID']]

y = df['MaintenanceFlag']

# Train-test split (IMPORTANT: stratify for imbalance)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Model (handles imbalance)
model = RandomForestClassifier(
    n_estimators=100,
    class_weight='balanced',
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
print("===== CLASSIFICATION REPORT =====")
print(classification_report(y_test, y_pred))

# Predict probabilities
probs = model.predict_proba(X_test)[:, 1]

# Combine results
results = X_test.copy()
results['Actual'] = y_test.values
results['Predicted_Prob'] = probs

# Top 20 high-risk rows
top_20 = results.sort_values(by='Predicted_Prob', ascending=False).head(20)

print("\n===== TOP 20 HIGH-RISK MACHINES =====")
print(top_20)

# Save output
top_20.to_excel("Top_20_High_Risk.xlsx", index=False)