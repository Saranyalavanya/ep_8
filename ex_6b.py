import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import math


# Step 1: Importing the dataset
try:
    df = pd.read_csv(r"C:\Users\ADMIN\OneDrive\Documents\j\home_6b.csv")
    print("Dataset preview:")
    print(df.head())

except FileNotFoundError:
    print("Error: File not found. Check path.")
    exit()


# Step 2: Visualizing the data
plt.scatter(df['Age'], df['Bought insurance'], marker='+', color='red')
plt.xlabel('Age')
plt.ylabel('Bought Insurance (0 = No, 1 = Yes)')
plt.title('Age vs Bought Insurance')
plt.show()


# Step 3: Checking columns
if 'Age' not in df.columns or 'Bought insurance' not in df.columns:
    print("Error: Required columns missing")
    exit()


# Step 4: Train test split
X_train, X_test, y_train, y_test = train_test_split(
    df[['Age']],
    df['Bought insurance'],
    train_size=0.8
)

print("Test data preview:")
print(X_test.head())


# Step 5: Logistic Regression model
model = LogisticRegression()
model.fit(X_train, y_train)


# Step 6: Predictions
y_predicted = model.predict(X_test)

print("\nPredicted values:")
print(y_predicted)

accuracy = model.score(X_test, y_test)
print(f"\nModel Accuracy: {accuracy:.2f}")


# Step 7: Probabilities
print("\nPredicted probabilities:")
print(model.predict_proba(X_test))


# Step 8: Coefficients
print("\nModel coefficient:", model.coef_)
print("Model intercept:", model.intercept_)


# Step 9: Sigmoid
def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def prediction_function(age):

    z = model.coef_[0][0] * age + model.intercept_[0]

    y = sigmoid(z)

    return y


# Step 10: Manual prediction

age = 35
pred_35 = prediction_function(age)
print(f"\nPredicted probability for age {age}: {pred_35:.4f}")

age = 43
pred_43 = prediction_function(age)
print(f"Predicted probability for age {age}: {pred_43:.4f}")