import pandas as pd
from sklearn import linear_model
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# Load the dataset
df = pd.read_csv(r"C:\Users\ADMIN\OneDrive\Documents\j\home.csv")

# Strip any leading or trailing spaces from column names
df.columns = df.columns.str.strip()

# Data Preprocessing: Fill missing values
df['bedrooms'] = df['bedrooms'].fillna(df['bedrooms'].median())
df['Age (years)'] = df['Age (years)'].fillna(df['Age (years)'].median())

# Features and target
X = df.drop('Price ($)', axis='columns')
y = df['Price ($)']

# Split the data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
reg = linear_model.LinearRegression()

# Train
reg.fit(X_train, y_train)

# Predict
y_pred = reg.predict(X_test)

# Evaluation
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"Mean Squared Error: {mse}")
print(f"R-squared: {r2}")

# Model details
print(f"Model Coefficients: {reg.coef_}")
print(f"Model Intercept: {reg.intercept_}")

# Prediction 1
new_data = [[3000, 3, 40]]
predicted_price = reg.predict(new_data)

print(
    f"Predicted Price for 3000 sqrft, 3 bedrooms, 40 years old: {predicted_price[0]}"
)

# Prediction 2
new_data_2 = [[2500, 4, 5]]
predicted_price_2 = reg.predict(new_data_2)

print(
    f"Predicted Price for 2500 sqrft, 4 bedrooms, 5 years old: {predicted_price_2[0]}"
)