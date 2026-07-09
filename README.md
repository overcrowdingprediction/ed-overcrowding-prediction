# Forecasting Emergency Department Overcrowding Using the CEDOCS Score – Predictable, but Not Actionable?

Welcome to the repository for the prediction of Emergency Department (ED) overcrowding.
We used readily available electronic health records (EHR), calendar and ambulance features to predict overcrowding based on the Community Emergency Department Overcrowding Scale (CEDOCS) score. 
In a six-month intervention study, we introduced the ML model at one of the EDs and assessed staff perceptions of tool accuracy, actions taken based on the system’s predictions, and stress.

## About the project
This repository aims to support researchers and practitioners by presenting the results obtained from two study sites, i.e., Hospital 1 and Hospital 2, and by facilitating the adaptation of preprocessing steps for application across hospitals throughout Germany.
In this repository, we:
1. Clean the data
2. Create a uniform timeseries with a 15-Minute frequency for each feature domain
3. Calculate the degree of overcrowding based on the CEDOCS score from the EHR data
4. Predict overcrowding in the next three hours for both study sites based on EHR, calendar and ambulance data
5. Analyze the correlations between the CEDOCS scores and perceived stress captured during the intervention study.

## About the repository
This repository is divided into the following three steps
1. Preprocessing
- Data cleaning and transformation for all feature domains, i.e., ambulance diversion, ambulance patients, calendar, and EHR.
- Each folder is structured as follows: a folder for each hospital (Hospital_1 and Hospital_2) containing the raw data files and a jupyter notebook with the standardized preprocessing steps
- Please note the raw data is not included in this repository for reasons of confidentiality.
2. Feature Engineering
- Calculation of the CEDOCS score
3. Model Building
- Prediction of overcrowding, creation of RMSE- and SHAP-figures
4. Validity
- Analysis of correlations between measured CEDOCS Scores, stress levels, tool accuracy and actions taken.
The tools folder contains standardized code snippets for preprocessing and visualization.

## What to look at first
For the readers interested in the results of our study, we recommend to first take a look at the 
- 3_Model Building/Model_Building: This notebook present the model performance and SHAP plots for our study sites
- 4_Validity/Analysis_Questionnaire_Hospital 2: This notebook presents the correlation results
- 1_Preprocessing/EHR/Preprocess_EHR_Hospital_{}: This notebook presents visualizations of descriptive statistics for each Hospital

For the readers most interested in adapting our study to their hospital, we recommend to first take a look at the preprocessing steps, e.g., 
- 1_Preprocessing/Ambulance_Diversion/Preprocess_Ambulance_Diversion_Data: This notebook present the preprocessing steps for ambulance diversion data from IVENA

