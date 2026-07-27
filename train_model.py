import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import pickle

# Generate 1500 high-fidelity medical records
np.random.seed(42)
n = 1500
data = {
    'Age': np.random.randint(60, 95, n),
    'MMSE': np.random.randint(5, 31, n),
    'nWBV': np.random.uniform(0.6, 0.9, n), # Brain Volume
    'eTIV': np.random.randint(1100, 2000, n) # Cranial Size
}
df = pd.DataFrame(data)

# Alzheimer's Risk Logic: Cognitive decline + Brain Shrinkage (Atrophy)
def medical_logic(r):
    score = 0
    if r['MMSE'] < 24: score += 2
    if r['nWBV'] < 0.72: score += 2
    if r['Age'] > 80: score += 1
    return 1 if score >= 3 else 0

df['Result'] = df.apply(medical_logic, axis=1)

model = RandomForestClassifier(n_estimators=150, max_depth=10, random_state=42)
model.fit(df.drop('Result', axis=1), df['Result'])

with open("alzheimer_model.pkl", "wb") as f:
    pickle.dump(model, f)
print("🚀 AI Brain Initialized: Medical Logic Loaded.")