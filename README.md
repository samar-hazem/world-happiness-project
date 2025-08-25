## World Happiness Report Analysis

This project analyzes the World Happiness Report (2015–2019) dataset using Python.
It covers data preprocessing, exploratory data analysis (EDA), feature engineering, and statistical modeling to explore the relationship between well-being factors and happiness scores.

## Project Workflow

1. Data Preprocessing
Merging yearly CSV files (2015–2019) into one dataset.
Standardizing column names across different years.
Handling missing values (using mean/mode imputation).
Detecting and fixing outliers (using IQR method & Winsorization).
Feature scaling with MinMax normalization.

2. Exploratory Data Analysis (EDA)
Distributions: Visualizing feature distributions using histograms & KDE plots.
Relationships: Scatter plots & pair plots showing correlations (e.g., GDP vs. Happiness).
Trends: Analyzing how happiness and related features changed from 2015 to 2019.
Comparisons:
Boxplots of happiness scores across years.
Top 10 countries by GDP per capita and Wellbeing Score.

3. Feature Engineering
Created a new feature: Wellbeing Score = average of
GDP per Capita
Healthy life expectancy
Social support
Freedom

4. Statistical Modeling
Built a Linear Regression model to predict Happiness Score from Wellbeing Score.
Model Evaluation:
R² score (goodness of fit).
Coefficients (slope & intercept).
Insights: Higher Wellbeing Score strongly correlates with higher Happiness Score.

## Features

Data cleaning (missing values, outliers).
Normalization & feature scaling.
Exploratory Data Analysis (EDA) with rich visualizations.
Feature engineering to create composite indicators.
Linear regression model to understand well-being vs. happiness.

## Requirements

Python 3.7 or higher
Libraries:
pandas
numpy
matplotlib

## Example Insights

Countrie with higher GDP per Capita tend to score higher in happiness, but GDP alone doesn’t fully explain happiness.
Social support and freedom are equally strong contributors.
The Wellbeing Score is a strong predictor of happiness across years.

 Author: Samar Abokmail
 Student & Python Enthusiast

seaborn

scikit-learn
