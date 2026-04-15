import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.ensemble import RandomForestRegressor
import numpy as np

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

y = df['DefectCount']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("===== MODEL PERFORMANCE =====")
print(f"MAE  : {mae:.4f}")
print(f"RMSE : {rmse:.4f}")