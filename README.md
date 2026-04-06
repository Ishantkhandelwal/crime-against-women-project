# Crime Against Women Analysis & Prediction

This project analyzes **crime against women data** using **Python, Data Cleaning, EDA, Data Visualization, and Machine Learning (Linear Regression)**.  
The goal of this project is to understand patterns in crime data and **predict the number of Rape cases** using other related crime features.

---

## 📌 Project Objective

The main objectives of this project are:

- Load and clean a real-world dataset
- Handle missing values and duplicate records
- Perform **Exploratory Data Analysis (EDA)**
- Visualize important crime-related patterns
- Convert text/categorical data into numeric form
- Build a **Linear Regression model**
- Evaluate the model using:
  - **R² Score**
  - **Mean Squared Error (MSE)**

---

## 📂 Dataset Used

**File Name:** `Project_Dataset.xlsx`

### Important Columns Used:
- State
- District
- Dowry Deaths
- Cruelty by Inlaws
- Human Trafficking
- Rape
- Cyber Crimes
- Child Rape
- Sexual Harassment
- POCSO Act

---

## ⚙️ Technologies / Libraries Used

This project uses the following Python libraries:

- `pandas`
- `numpy`
- `matplotlib`
- `seaborn`
- `scikit-learn`

---

## 🚀 Project Workflow

### 1. Data Loading
- Read dataset from Excel file using `pandas`

### 2. Data Cleaning
- Remove duplicate rows
- Fill missing values
- Clean column names
- Convert categorical columns into numeric codes

### 3. Exploratory Data Analysis (EDA)
- Dataset shape and structure
- Summary statistics
- Missing value checking
- Top states and districts analysis

### 4. Data Visualization
The following visualizations are included:
- Histogram
- Boxplot
- Scatter Plot
- Bar Chart
- Heatmap
- Regression Plot
- Actual vs Predicted Plot

### 5. Machine Learning
A **Linear Regression** model is used to predict:

> **Rape cases** using other related crime features

### 6. Model Evaluation
The model is evaluated using:

- **R² Score**
- **Mean Squared Error (MSE)**

---

## 📈 Features Used for Prediction

The model uses these input features:

- Dowry Deaths
- Cruelty by Inlaws
- Human Trafficking
- Cyber Crimes
- Child Rape
- Sexual Harassment
- POCSO Act
- State
- District

### Target Variable:
- `Rape`

---

## 📊 Output / Results

The project prints:

- Dataset information
- Missing values
- Summary statistics
- Linear Regression coefficients
- Intercept
- **R² Score**
- **MSE**

It also shows different plots for better understanding of the data and prediction results.

---

## 🧠 Machine Learning Model Used

### Linear Regression
Linear Regression is used in this project because:
- It is simple and easy to understand
- It works well for regression problems
- It helps in predicting continuous numerical values

---

## 📌 Example Evaluation Metrics

Example outputs may look like:

```python
R^2 Score: 0.6587
MSE: 914.7964
