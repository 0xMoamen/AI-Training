# Tasks Repository

This repository contains a collection of data science, programming, and analytics tasks completed as part of learning and practice. Tasks are organized by category to help you find what you're looking for.

## Categories

### 1. Python Fundamentals & OOP
Contains basic Python scripts covering variables, conditionals, dictionaries, and object-oriented programming concepts.

- **Task 1-3** (`Task1_MoamenOsama.py`): Product inventory system with pricing, quantities, and categories. Includes dictionary operations, input validation, and a class hierarchy (`myProduct` → `Electronics` with warranty months).

### 2. Data Cleaning & Preprocessing
Focuses on real-world data cleaning tasks - handling missing values, currency conversion, text processing, and feature engineering.

- **Task 6** (`Task6/`): Car pricing data cleaning pipeline. Handles:
  - Missing value imputation with median
  - Currency conversion (Lakh/Cr to USD)
  - Text cleaning (removing "km/kg", "kmpl", "bhp", "CC" suffixes)
  - Label encoding for categorical features
  - Export to CLEAN.csv

### 3. Machine Learning Classification
Various classification tasks including fraud detection, churn prediction, and model building with proper evaluation.

- **Task 17** (`Task17/`): Credit card fraud detection on imbalanced dataset. Includes:
  - EDA of class distribution (0.17% fraud)
  - Train/test split with stratification
  - Logistic regression baseline (99.92% accuracy)
  - Note: Baseline is high due to class imbalance

- **Task 23** (`Task23/`): TensorFlow/Keras customer churn prediction using Telco dataset. Features:
  - Neural network model building
  - Model evaluation with classification report, confusion matrix, ROC AUC

- **Task 35** (`Task35/`): Credit card fraud analysis with MLflow tracking. Includes:
  - Multiple model training (Logistic Regression, SVM, Naive Bayes)
  - MLflow experiment tracking
  - ROC curve baseline comparison
  - Model artifacts and runs logged

### 4. Time Series & Sequences
Focuses on time-dependent data and sequential modeling.

- **Task 28** (`Task28/`): Monthly milk production time series. Features:
  - Timeseries data loading and preprocessing
  - LSTM/GRU model architecture
  - Model training and evaluation with RMSE/MAE

### 5. Text Classification & NLP
Text analysis and spam detection tasks.

- **Task 30** (`Task30/`): SMS spam detection using Naive Bayes pipeline. Features:
  - TF-IDF vectorization of text messages
  - Multinomial Naive Bayes classification
  - Accuracy evaluation on SMS dataset
  - Distinguishes between ham (legitimate) and spam messages

### 6. Data Analysis & Exploration
General data analysis tasks with pandas and visualization.

- **Task 9** (`Task9/`): Power BI / DAX formulas for workforce metrics including average performance scores, payroll ratios, headcount calculations, and year-over-year salary comparisons.

- **Task 20** (`Task20/`): Marketing customer dataset analysis. Features:
  - Customer demographics and purchasing patterns
  - RFM-style analysis (Fresh, Milk, Grocery, Detergents_Paper, Delicassen)
  - Channel and Region segmentation

### 7. Image Processing
OpenCV-based image manipulation and analysis tasks.

- **Task 25** (`Task25/`): Image processing fundamentals. Features:
  - RGB/Grayscale conversion
  - Pixel intensity analysis
  - Custom grayscale formula comparison
  - Image matrix operations

### 8. Marketing & Business Intelligence
Automated marketing copy generation and campaign tools.

- **Task 39** (`Task39/SKILL.md`): Multi-Channel Campaign Velocity Engine. Features:
  - Takes a 1-page marketing brief as input
  - Generates Meta Ads copy (short, punchy with hook/headline/CTA)
  - Generates LinkedIn Posts (professional tone, problem-solution structure, hashtags)
  - Generates Email Sequences (3-email launch sequence)
  - Filters forbidden buzzwords
  - Output formatted in clear Markdown sections

## Quick Navigation

| Category | Key Tasks |
|----------|-----------|
| Python Fundamentals | Task 1-3 |
| Data Cleaning | Task 6 |
| ML Classification | Task 17, 23, 35 |
| Time Series | Task 28 |
| Text Classification | Task 30 |
| Data Analysis | Task 9, 20 |
| Image Processing | Task 25 |
| Marketing Automation | Task 39 |

## Setup

Each task may have its own dependencies. Most tasks use standard data science stack:
- `pandas`, `numpy`, `scikit-learn`
- `tensorflow`, `keras` (for deep learning tasks)
- `matplotlib`, `seaborn` (for visualization)
- `mlflow` (for experiment tracking in Task 35)

See individual task directories for specific setup instructions and run details.