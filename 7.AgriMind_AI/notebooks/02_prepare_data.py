
import pandas as pd

# Load dataset
df = pd.read_csv(r"C:\Users\Gopi Reddy\NIT7PM\New_project\7.AgriMind_AI\datasets\raw\crop_recommendation.csv")

# Separate input features (X)
X = df.drop("label", axis=1)

# Separate target variable (y)
y = df["label"]

# Display features
print("INPUT FEATURES:")
print(X.head())

# Display target
print("\nTARGET VALUES:")
print(y.head())

# Check shapes
print("\nFEATURE SHAPE:", X.shape)
print("TARGET SHAPE:", y.shape)


from sklearn.model_selection import train_test_split

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Display dataset sizes
print("\nTRAINING DATA SHAPE:", X_train.shape)
print("TESTING DATA SHAPE:", X_test.shape)

print("\nTRAINING TARGET SHAPE:", y_train.shape)
print("TESTING TARGET SHAPE:", y_test.shape)

from sklearn.ensemble import RandomForestClassifier

# Create the Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

print("\nRandom Forest model created successfully!")

# Train the Random Forest model
model.fit(X_train, y_train)

print("\nModel training completed successfully!")

# Make predictions using testing data
y_pred = model.predict(X_test)

print("\nACTUAL CROP VALUES:")
print(y_test.head(10).values)

print("\nPREDICTED CROP VALUES:")
print(y_pred[:10])

from sklearn.metrics import accuracy_score

# Calculate model accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nMODEL ACCURACY:", accuracy * 100, "%")

from sklearn.metrics import classification_report

# Detailed model evaluation
print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred))

import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

# Create confusion matrix
cm = confusion_matrix(y_test, y_pred, labels=model.classes_)

# Display confusion matrix
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

fig, ax = plt.subplots(figsize=(14, 14))
display.plot(ax=ax, xticks_rotation=90, cmap="Blues", colorbar=False)

plt.title("AgriMind AI - Crop Prediction Confusion Matrix")
plt.tight_layout()
plt.show()

import joblib

# Save the trained model
joblib.dump(model, "models/crop_recommendation_model.pkl")

print("\nModel saved successfully!")

# Load the saved model
loaded_model = joblib.load("models/crop_recommendation_model.pkl")

print("\nSaved model loaded successfully!")

# Test prediction using the loaded model
sample_input = X_test.iloc[[0]]

prediction = loaded_model.predict(sample_input)

print("\nSAMPLE INPUT:")
print(sample_input)

print("\nPREDICTED CROP:", prediction[0])
print("ACTUAL CROP:", y_test.iloc[0])