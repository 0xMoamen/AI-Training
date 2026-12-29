# Tasks Repository - Organized by Category

This repository contains data science, programming, and analytics tasks organized by category for easy navigation.

## Category Structure

### 1. Python_Fundamentals
Basic Python scripts covering variables, conditionals, dictionaries, and object-oriented programming concepts.

**Files:**
- `python_basics_intro.py` - Product inventory system with pricing, quantities, categories, and class hierarchy (myProduct → Electronics with warranty)

### 2. Data_Cleaning
Real-world data cleaning tasks - handling missing values, currency conversion, text processing, and feature engineering.

**Files:**
- `raw_cars_dataset.csv` - Original car pricing data
- `cleaned_cars_dataset.csv` - Cleaned dataset with imputed values and currency conversion
- `data_cleaning_pipeline.py` - Complete cleaning script handling:
  - Missing value imputation with median
  - Currency conversion (Lakh/Cr to USD)
  - Text cleaning (removing units like "km/kg", "kmpl", "bhp", "CC")
  - Label encoding for categorical features
  - Export to cleaned CSV

### 3. ML_Classification
Machine learning classification tasks including fraud detection, churn prediction, and model building with proper evaluation.

**Files:**
- `credit_card_fraud_mlflow.ipynb` - Task 35: Credit card fraud analysis with MLflow tracking, multiple model training (Logistic Regression, SVM, Naive Bayes), and experiment tracking
- `customer_churn_prediction.ipynb` - Task 23: TensorFlow/Keras customer churn prediction using Telco dataset with neural networks
- `credit_fraud_detection.ipynb` - Task 17: Credit card fraud detection on imbalanced dataset with stratified train/test split and logistic regression baseline

### 4. Time_Series
Time-dependent data and sequential modeling tasks.

**Files:**
- `monthly_milk_production_timeseries.ipynb` - Task 28: Monthly milk production time series with LSTM/GRU model architecture
- `monthly_milk_production_data.zip` - Dataset containing monthly milk production records
- `timeseries_requirements.txt` - Required dependencies

### 5. Text_Classification
Text analysis and spam detection tasks.

**Files:**
- `sms_spam_dataset.zip` - SMS spam collection dataset
- `sms_spam_classification.ipynb` - Task 30: SMS spam detection using Naive Bayes pipeline with TF-IDF vectorization

### 6. Data_Analysis
General data analysis tasks with pandas, Power BI, and visualization.

**Files:**
- `powerbi_workforce_metrics.pbix` - Task 9: Power BI dataset with DAX formulas for workforce metrics (average performance, payroll ratios, headcount, YoY salary comparison)
- `powerbi_workforce_metrics.png` - Associated Power BI report screenshot
- `dax_formulas.txt` - DAX formula reference for workforce calculations

### 7. Image_Processing
OpenCV-based image manipulation and analysis tasks.

**Files:**
- `sample_image.jpg` - Source image for processing tasks
- `image_processing_pipeline.ipynb` - Task 25: Image processing fundamentals including RGB/Grayscale conversion, pixel intensity analysis, and custom grayscale formula comparison

### 8. Marketing_Automation
Automated marketing copy generation and campaign tools.

**Files:**
- `multi_channel_campaign_engine.md` - Task 39: Multi-Channel Campaign Velocity Engine that transforms a 1-page marketing brief into ready-to-publish copy for Meta Ads, LinkedIn, and Email with buzzword filtering

## Quick Navigation

| Category | Primary Focus | Key Tasks |
|----------|--------------|-----------|
| Python_Fundamentals | Basic programming | Task 1-3 |
| Data_Cleaning | Data preprocessing | Task 6 |
| ML_Classification | Model building & evaluation | Task 17, 23, 35 |
| Time_Series | Sequential data | Task 28 |
| Text_Classification | NLP & spam detection | Task 30 |
| Data_Analysis | Analysis & visualization | Task 9, 20 |
| Image_Processing | Image manipulation | Task 25 |
| Marketing_Automation | Copy generation | Task 39 |

## Setup

Each task may have its own dependencies. Most tasks use standard data science stack:
- `pandas`, `numpy`, `scikit-learn`
- `tensorflow`, `keras` (for deep learning tasks)
- `matplotlib`, `seaborn` (for visualization)
- `mlflow` (for experiment tracking)
- `powerbi` (for report files)

See individual task directories for specific setup instructions and run details.