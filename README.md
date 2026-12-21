
# Forest Fire Burned Area Analysis and Prediction

## Project Overview
This project analyzes historical forest fire records in Montesinho Natural Park, Portugal, from 2000 to 2003.

The objective is to understand historical fire patterns, predict burned area, and provide data-driven recommendations for forest monitoring and prevention resource allocation.

## Organization and Stakeholder
- Organization: Montesinho Natural Park, Portugal
- Industry: Environmental and Forest Management
- Stakeholder: Forest Management and Fire Prevention Team
- Role: Business Analyst

## Dataset
The dataset is obtained from the UCI Machine Learning Repository.

Dataset: Forest Fires
Source: https://archive.ics.uci.edu/dataset/162/forest+fires

The dataset contains 517 records and 13 original columns, including meteorological conditions, geographical coordinates, and burned area.

## Analytical Methods

### 1. Descriptive Analytics
- Monthly fire record analysis
- Burned area distribution
- Weather and burned area relationships
- Geographical distribution of fire incidents

### 2. Predictive Analytics
- Dummy Regressor as a baseline model
- Random Forest Regression
- Model evaluation using MAE, RMSE, and R-squared
- Feature importance analysis

### 3. Prescriptive Analytics
- Monitoring priority classification
- Low, Medium, and High priority categories
- Resource allocation recommendations

## Tools
- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Plotly

## Repository Structure
- `data/`: Raw and processed datasets and analytical outputs
- `notebooks/`: Google Colab analysis notebook
- `dashboard/`: Streamlit dashboard application
- `pipeline/`: Data pipeline diagram
- Final report: Project documentation

## Limitations
- The dataset contains only 517 historical fire records.
- The observations cover one park from 2000 to 2003.
- The model predicts burned area for recorded fire incidents, not the probability of a fire occurring.
- Predictions and monitoring priorities require further validation before operational use.

## Academic Purpose
This project is developed for an academic Business Analytics assignment.
