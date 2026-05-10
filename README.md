# Stroke Risk Prediction — CS 4375 Machine Learning
**University of Texas at Dallas | Prof. Rishabh Iyer | Due: May 9, 2026**

## Project Overview
This project builds a stroke risk prediction system using the Kaggle Healthcare Stroke Dataset. 
It is a binary classification task predicting stroke (1) vs no stroke (0) using 5,110 patient records.
The central challenge is severe class imbalance — only 4.87% of patients had a stroke.

## Dataset
Download `healthcare-dataset-stroke-data.csv` from Kaggle:
https://www.kaggle.com/datasets/fedesoriano/stroke-prediction-dataset
Place it in the `data/` folder.

## How to Run
Run scripts in this exact order:

1. `python ingest.py` — loads CSV into SQLite database
2. `python cleandata.py` — imputes missing BMI values
3. `eda.py` - runs exploratory data analysis 
4. Open and run `features.ipynb` — EDA, feature engineering, modeling, SHAP

