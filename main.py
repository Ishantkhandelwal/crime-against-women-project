
# CRIME AGAINST WOMEN PROJECT


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


#  Load Dataset

df = pd.read_excel("Project_Dataset.xlsx")


print("First 5 rows: ")
print(df.head())

print("Shape of Dataset")
print(df.shape)

print("Columns Name: ")
print(df.columns)

print("Dataset info: ")
print(df.info())

print("Missing Values")
print(df.isnull().sum())


# Clean Column Names

df.columns = df.columns.str.strip()
df.columns = df.columns.str.replace("\n", "", regex=False)

print("Cleaned Column Name: ")
print(df.columns)


# Selecting Important Columns

df = df[[
    "State",
    "District",
    "Dowry Deaths",
    "Cruelty by Inlaws",
    "Human Trafficking",
    "Rape",
    "Cyber Crimes",
    "Child Rape",
    "Sexual Harassment",
    "POCSO Act"
]]

print("New Dataset")
print(df.head())


#Data Cleaning

# Remove Duplicate Rows: 
df = df.drop_duplicates()

# Fill missing values
df["State"] = df["State"].fillna(df["State"].mode()[0])
df["District"] = df["District"].fillna(df["District"].mode()[0])

df["Dowry Deaths"] = df["Dowry Deaths"].fillna(df["Dowry Deaths"].median())
df["Cruelty by Inlaws"] = df["Cruelty by Inlaws"].fillna(df["Cruelty by Inlaws"].median())
df["Human Trafficking"] = df["Human Trafficking"].fillna(df["Human Trafficking"].median())
df["Rape"] = df["Rape"].fillna(df["Rape"].median())
df["Cyber Crimes"] = df["Cyber Crimes"].fillna(df["Cyber Crimes"].median())
df["Child Rape"] = df["Child Rape"].fillna(df["Child Rape"].median())
df["Sexual Harassment"] = df["Sexual Harassment"].fillna(df["Sexual Harassment"].median())
df["POCSO Act"] = df["POCSO Act"].fillna(df["POCSO Act"].median())

print("Missing Values after cleaning: ")
print(df.isnull().sum())

print("Shape after cleaning: ")
print(df.shape)


# EDA

print("Numerical Summary: ")
print(df.describe())

print("Top 10 States in Crime")
print(df["State"].value_counts().head(10))

print("Top 10 District in Crime")
print(df["District"].value_counts().head(10))


# Visualizations


# Histogram
plt.figure(figsize=(8,5))
sns.histplot(df["Rape"], bins=20, kde=True)
plt.title("Distribution of Rape Cases")
plt.xlabel("Rape Cases")
plt.ylabel("Frequency")
plt.show()

# Boxplot
plt.figure(figsize=(8,5))
sns.boxplot(x=df["Rape"])
plt.title("Boxplot of Rape Cases")
plt.show()

# Scatter Plot
plt.figure(figsize=(8,5))
sns.scatterplot(x=df["Child Rape"], y=df["Rape"],hue=df['State'])
plt.title("Child Rape vs Rape")
plt.xlabel("Child Rape")
plt.ylabel("Rape")
plt.show()

# Bar Chart - Top 10 States
plt.figure(figsize=(12,5))
df["State"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 States in Dataset")
plt.xlabel("State")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

# Bar Chart - Average Rape cases by State
plt.figure(figsize=(12,5))
df.groupby("State")["Rape"].mean().sort_values(ascending=False).head(10).plot(kind="bar")
plt.title("Top 10 States by Average Rape Cases")
plt.xlabel("State")
plt.ylabel("Average Rape Cases")
plt.xticks(rotation=45)
plt.show()


# Convert Text into Numbers

#cat Used to access category functions
#codes Gives each category a number code
df["State"] = df["State"].astype("category").cat.codes
df["District"] = df["District"].astype("category").cat.codes


# HEATMAP

plt.figure(figsize=(10,6))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()


# LINEAR REGRESSION
# Predict Rape using Child Rape

x = df[[
    "Dowry Deaths",
    "Cruelty by Inlaws",
    "Human Trafficking",
    "Cyber Crimes",
    "Child Rape",
    "Sexual Harassment",
    "POCSO Act",
    "State",
    "District"
]]
y = df[["Rape"]]

# train-test split
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

# train linear regression model
model = LinearRegression()
model.fit(x_train, y_train)

print("Linear Regression Results: ")
print("Slope:", model.coef_)         # slope
print("Intercept:", model.intercept_) # intercept point

# predict
y_pred = model.predict(x_test)

# evaluate
print("R^2 Score:", round(r2_score(y_test, y_pred), 4))
print("MSE:", round(mean_squared_error(y_test, y_pred), 4))


# plot regression line
plt.figure(figsize=(8,5))
sns.regplot(x="Child Rape", y="Rape", data=df, line_kws={"color":"red"})

plt.title("Linear Regression: Child Rape vs Rape")
plt.xlabel("Child Rape")
plt.ylabel("Rape")
plt.grid(True)
plt.show()

