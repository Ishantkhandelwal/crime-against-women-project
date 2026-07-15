# 🚨 Crime Against Women in India — Data Analysis & Prediction

A comprehensive **Exploratory Data Analysis (EDA)** and **Machine Learning** project that analyzes district-level crime data against women across India. The project uncovers patterns, identifies high-risk regions, and builds a **Linear Regression** model to predict rape cases based on related crime indicators.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Dataset](#dataset)
- [Features Analyzed](#features-analyzed)
- [Project Workflow](#project-workflow)
- [Visualizations](#visualizations)
- [Machine Learning Model](#machine-learning-model)
- [Tech Stack](#tech-stack)
- [Installation & Usage](#installation--usage)
- [Project Structure](#project-structure)
- [Screenshots](#screenshots)
- [License](#license)

---

## 🔍 Overview

Crimes against women remain a critical issue in India. This project leverages **data science techniques** to:

- **Clean & preprocess** real-world crime data at the district level
- **Explore** distributions, correlations, and regional hotspots
- **Visualize** crime patterns through various chart types
- **Predict** rape case counts using a **Multi-Feature Linear Regression** model

The analysis covers crime categories including Dowry Deaths, Cruelty by In-laws, Human Trafficking, Rape, Cyber Crimes, Child Rape, Sexual Harassment, and POCSO Act violations.

---

## 📊 Dataset

| Detail           | Description                                                     |
| ---------------- | --------------------------------------------------------------- |
| **File**         | `Project_Dataset.xlsx`                                          |
| **Granularity**  | District-level records across Indian states                     |
| **Format**       | Excel (`.xlsx`)                                                 |
| **Key Columns**  | State, District, and 8 crime categories (see below)             |

---

## 🏷️ Features Analyzed

| Feature               | Description                                     |
| --------------------- | ----------------------------------------------- |
| **State**             | Indian state name                               |
| **District**          | District within the state                       |
| **Dowry Deaths**      | Number of dowry-related deaths                  |
| **Cruelty by Inlaws** | Cases of cruelty by husband/in-laws             |
| **Human Trafficking** | Reported human trafficking cases                |
| **Rape**              | Reported rape cases *(target variable)*         |
| **Cyber Crimes**      | Cyber crimes against women                      |
| **Child Rape**        | Rape cases involving minors                     |
| **Sexual Harassment** | Sexual harassment cases                         |
| **POCSO Act**         | Cases under the POCSO Act                       |

---

## ⚙️ Project Workflow

```
1. Data Loading
   └── Read Excel dataset using Pandas

2. Data Cleaning
   ├── Strip & clean column names
   ├── Remove duplicate rows
   ├── Fill missing values (mode for categorical, median for numerical)
   └── Handle outliers using IQR Capping

3. Exploratory Data Analysis (EDA)
   ├── Statistical summary (describe)
   ├── Top states & districts by crime frequency
   └── Correlation analysis

4. Data Visualization
   ├── Histogram (distribution of rape cases)
   ├── Boxplot (outlier detection)
   ├── Scatter plot (Child Rape vs Rape)
   ├── Bar chart (Top 10 states)
   ├── Pair plot (multi-feature relationships)
   └── Heatmap (correlation matrix)

5. Machine Learning
   ├── Feature selection (7 crime indicators)
   ├── Train-Test split (80/20)
   ├── Linear Regression model training
   └── Evaluation (R² Score, MSE)
```

---

## 📈 Visualizations

The project generates the following visualizations:

| Visualization          | Purpose                                                  |
| ---------------------- | -------------------------------------------------------- |
| **Histogram**          | Distribution of rape cases with KDE curve                |
| **Boxplot**            | Identify outliers in rape case data                      |
| **Scatter Plot**       | Relationship between Child Rape and Rape cases by state  |
| **Bar Chart**          | Top 10 states by crime record count                      |
| **Pair Plot**          | Multi-feature relationship overview                      |
| **Correlation Heatmap**| Strength of relationships between all crime categories   |
| **Regression Plot**    | Linear regression fit: Child Rape vs Rape                |

---

## 🤖 Machine Learning Model

### Linear Regression

- **Objective:** Predict the number of rape cases in a district based on other crime indicators
- **Features Used:**
  - Dowry Deaths, Cruelty by In-laws, Human Trafficking, Cyber Crimes, Child Rape, Sexual Harassment, POCSO Act
- **Target Variable:** Rape cases
- **Train-Test Split:** 80% training / 20% testing
- **Evaluation Metrics:**
  - **R² Score** — Measures how well the model explains variance
  - **MSE (Mean Squared Error)** — Measures average prediction error

---

## 🛠️ Tech Stack

| Technology          | Purpose                          |
| ------------------- | -------------------------------- |
| **Python 3.x**      | Core programming language        |
| **Pandas**          | Data manipulation & analysis     |
| **NumPy**           | Numerical computing              |
| **Matplotlib**      | Static data visualizations       |
| **Seaborn**         | Statistical visualizations       |
| **Scikit-learn**    | Machine learning (Linear Regression, metrics) |

---

## 🚀 Installation & Usage

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

```bash
# Clone the repository
git clone https://github.com/your-username/crime-against-women-project.git
cd crime-against-women-project

# Install dependencies
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl

# Run the analysis
python new.py
```

> **Note:** `new.py` is the improved version with outlier handling (IQR capping) and pair plots. `main.py` is the original baseline version.

---

## 📁 Project Structure

```
crime-against-women-project/
│
├── main.py                  # Original analysis script
├── new.py                   # Improved script (with outlier handling & pair plots)
├── Project_Dataset.xlsx     # Source dataset
├── Project Report.pages     # Detailed project report
├── README.md                # Project documentation
│
└── Screenshots/             # Saved visualization outputs
    ├── Bar Chart.png
    ├── Boxplot.png
    ├── Heatmap.png
    ├── Linear Regression.png
    ├── Pait Plot.png
    ├── Scatter plot.png
    └── histogram.png
```

---

## 📸 Screenshots

### Histogram — Distribution of Rape Cases
![Histogram](Screenshots/histogram.png)

### Boxplot — Outlier Detection
![Boxplot](Screenshots/Boxplot.png)

### Scatter Plot — Child Rape vs Rape
![Scatter Plot](Screenshots/Scatter%20plot.png)

### Bar Chart — Top 10 States
![Bar Chart](Screenshots/Bar%20Chart.png)

### Pair Plot — Multi-Feature Relationships
![Pair Plot](Screenshots/Pait%20Plot.png)

### Correlation Heatmap
![Heatmap](Screenshots/Heatmap.png)

### Linear Regression Plot
![Linear Regression](Screenshots/Linear%20Regression%20.png)

---

## 📄 License

This project is for **educational and research purposes only**.

---

<p align="center">
  Made with ❤️ for Data Science & Social Awareness
</p>
