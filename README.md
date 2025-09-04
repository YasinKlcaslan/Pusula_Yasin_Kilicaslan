# Pusula Talent Academy Data Science Case Study 2025

**Yasin Kılıçaslan**  
**Email: yasinklcaslan610@gmail.com**  
**Date: September 2025**

## Project Overview

This project is a comprehensive data science case study for Pusula Talent Academy's Talent Program 2025. The project focuses on predicting treatment duration (`TedaviSuresi`) using various patient characteristics and medical features through exploratory data analysis (EDA) and machine learning preprocessing techniques.

### Objectives

- Perform comprehensive exploratory data analysis on healthcare data
- Build a robust data preprocessing pipeline for machine learning
- Analyze patterns and relationships in treatment duration data
- Create reusable preprocessing components for model deployment

## Project Structure

```
Pusula_Yasin_Kilicaslan/
├── README.md                          # Project documentation
├── EDA.py                             # Exploratory Data Analysis script
├── preprocessing.py                   # Data preprocessing pipeline
├── Talent_Academy_Case_DT_2025.xlsx   # Original dataset
├── Processed_Data.xlsx                # Processed dataset (Excel format)
├── Processed_Data.csv                 # Processed dataset (CSV format)
├── preprocessing_pipeline.pkl         # Saved preprocessing pipeline
├── EDA_Report.html                    # Automated EDA report
└── Pusula_Intern_Data_Science_2025.pdf # Project requirements
```

## Technologies Used

- **Python 3.x**
- **Data Analysis**: pandas, numpy
- **Machine Learning**: scikit-learn
- **Data Visualization**: matplotlib, seaborn
- **Automated Profiling**: ydata-profiling
- **Model Persistence**: joblib

## Prerequisites

Before running this project, make sure you have the following installed:

```bash
pip install pandas numpy scikit-learn matplotlib seaborn ydata-profiling joblib openpyxl
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YasinKlcaslan/Pusula_Yasin_Kilicaslan.git
cd pusula-data-science-case
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Exploratory Data Analysis

```bash
python EDA.py
```

This will:
- Display basic dataset information
- Generate visualizations for key variables
- Create an automated profiling report (`EDA_Report.html`)
- Show correlation analysis

### 4. Run Data Preprocessing

```bash
python preprocessing.py
```

This will:
- Load the original dataset
- Apply preprocessing transformations
- Save processed data in multiple formats
- Create a reusable preprocessing pipeline

## Data Description

The dataset contains patient information with the following characteristics:

- **Target Variable**: `TedaviSuresi` (Treatment Duration in sessions)
- **Features**: Various patient demographics and medical characteristics
- **Data Types**: Mixed (numerical and categorical features)

### Key Features Analyzed:
- **Numerical Features**: Automatically detected numeric columns
- **Categorical Features**: Automatically detected categorical columns (e.g., `Cinsiyet` - Gender)

## Data Preprocessing Pipeline

The preprocessing pipeline includes:

1. **Missing Value Imputation**:
   - Numerical features: Mean imputation
   - Categorical features: Most frequent value imputation

2. **Feature Scaling**:
   - StandardScaler for numerical features

3. **Categorical Encoding**:
   - One-Hot Encoding for categorical features
   - Handles unknown categories gracefully

4. **Pipeline Persistence**:
   - Saves the fitted pipeline for future use
   - Enables consistent preprocessing for new data

## Exploratory Data Analysis Features

### Automated Analysis:
- **Dataset Overview**: Shape, missing values, data types
- **Statistical Summary**: Descriptive statistics for all features
- **Distribution Analysis**: Target variable distribution visualization
- **Correlation Analysis**: Heatmap of feature correlations
- **Profiling Report**: Comprehensive automated report using ydata-profiling

### Visualizations:
- Treatment duration distribution
- Gender distribution (if available)
- Correlation matrix heatmap
- Additional insights through automated profiling

## Output Files

1. **Processed_Data.xlsx**: Processed dataset in Excel format
2. **Processed_Data.csv**: Processed dataset in CSV format
3. **preprocessing_pipeline.pkl**: Serialized preprocessing pipeline
4. **EDA_Report.html**: Comprehensive automated EDA report

## Usage Examples

### Using the Preprocessing Pipeline

```python
import joblib
import pandas as pd

# Load the saved pipeline
pipeline = joblib.load('preprocessing_pipeline.pkl')

# Apply to new data
new_data = pd.read_excel('new_patient_data.xlsx')
X_new = new_data.drop(columns=['TedaviSuresi'])
X_processed = pipeline.transform(X_new)
```

### Generating Custom EDA Reports

```python
from EDA import run_eda

# Generate EDA for custom dataset
df = run_eda('your_dataset.xlsx', 'custom_report.html')
```

## Contact

**Yasin Kılıçaslan**  
Email: yasinklcaslan610@gmail.com  
GitHub: https://github.com/YasinKlcaslan  
LinkedIn: https://www.linkedin.com/in/yasinkilicaslan

---