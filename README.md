# Domestic Flight Delay Prediction

**A Machine Learning Project for Predicting Domestic Flight Delays and Cancellations in South Korea**

This project uses historical domestic flight operation data and machine learning techniques to identify flights that are more likely to experience delays or cancellations.

The trained model is integrated into a Streamlit web application, providing both individual flight prediction and batch prediction through CSV file uploads.

---

## 1. Project Overview

Flight delays and cancellations can affect passengers, airlines, and airport operations.

The purpose of this project is to analyze historical domestic flight operation data in South Korea and develop a machine learning model that can identify flights at risk of disruption.

The project covers the complete machine learning workflow:

1. Data Collection
2. Data Preprocessing
3. Exploratory Data Analysis (EDA)
4. Model Training and Evaluation
5. Model Optimization and Selection
6. Web Application Development

The final Random Forest model is deployed through a Streamlit application, allowing users to enter flight information manually or upload a CSV file to receive prediction scores.

## 2. Key Features

### Manual Prediction
- Enter flight information directly through the web interface.
- Select a departure airport and flight category.
- Input airline, destination, flight date, and scheduled departure time.
- Generate a prediction score for an individual flight.

### CSV Prediction
- Upload a CSV file containing multiple flight records.
- Generate prediction scores for multiple flights.
- Display prediction results in a table.
- Download the results as a CSV file.

### Prediction Score
- Provides a model-generated score ranging from 0 to 100.
- A higher score indicates a greater likelihood of flight delay or cancellation.
- The score represents the model output and is not a calibrated probability.

## 3. Dataset

### Data Source

The dataset was collected from the MOLIT / Airportal domestic flight operation data service.

Source: [Airport Information Portal (Airportal)](https://www.airportal.go.kr/)

### Dataset Overview

| Category | Description |
|---|---|
| Data Source | MOLIT / Airportal |
| Data Period | December 2025 – November 2026 |
| Total Records | 474,197 |
| Number of Airports | 14 |
| Data Format | Excel (.xlsx) |
| Prediction Task | Binary Classification |

The dataset contains historical domestic flight operation records from 14 airports in South Korea.

### Target Variable Definition

The original flight status was converted into a binary target variable.

| Original Flight Status | Target Value | Description |
|---|---:|---|
| Departure | 0 | Normal departure |
| Delay | 1 | Delayed flight |
| Cancellation | 1 | Cancelled flight |
| Diversion | Excluded | Excluded from the prediction task |

Flight delays and cancellations were combined into a single positive class.

This approach formulates the problem as a binary classification task:

- **0:** Normal departure
- **1:** Flight delay or cancellation

Records with missing flight status and diverted flights were excluded from model training.

## 4. Data Preprocessing

Data preprocessing was performed to prepare the raw flight records for machine learning.

### 4.1 Data Cleaning

The following preprocessing steps were applied:

- Removed duplicate records.
- Handled missing values in important columns.
- Excluded records with missing target values.
- Removed diverted flights from the prediction dataset.
- Removed columns that were not suitable for model training.

### 4.2 Feature Selection

Features that could introduce data leakage or were unnecessary for prediction were removed.

The following columns were excluded:

| Feature | Reason |
|---|---|
| Departure / Arrival | Not required for the prediction task |
| Flight Number | Excluded from the selected feature set |
| Estimated Time | Not used in the final feature set |
| Actual Departure Time | Could cause data leakage |
| Delay Cause | Not available as a reliable pre-departure feature |

The remaining features included:

- Departure Airport
- Airline
- Flight Date
- Destination
- Flight Category
- Scheduled Departure Time

### 4.3 Feature Engineering

Additional time-based features were extracted from the flight date and scheduled departure time.

| Feature | Description |
|---|---|
| Month | Month of the scheduled flight |
| Weekday | Day of the week |
| Is Weekend | Indicates whether the flight is scheduled on a weekend |
| Hour Sin / Cos | Cyclical encoding of scheduled departure hour |
| Month Sin / Cos | Cyclical encoding of the month |

Cyclical encoding was applied to represent the periodic nature of time-related features.

For example, December and January are close to each other in the annual cycle, even though their numerical month values are far apart.

### 4.4 Categorical Encoding

Categorical features were transformed using One-Hot Encoding.

The encoder was configured with:

- `handle_unknown="ignore"`

This allows the preprocessing pipeline to handle previously unseen categories without raising an encoding error.

### 4.5 Dataset Splitting

The dataset was divided into training and test sets using stratified sampling.

| Parameter | Value |
|---|---|
| Test Size | 20% |
| Random State | 42 |
| Stratification | Target Variable |

A separate validation set was also created from the training data for model selection and threshold experiments.

The test set was reserved for final model evaluation.

## 5. Exploratory Data Analysis (EDA)

Exploratory Data Analysis was conducted to understand the distribution of flight operations and identify patterns associated with delays and cancellations.

The analysis focused on the following areas:

### 5.1 Target Distribution

The target variable showed a significant class imbalance.

| Class | Description | Distribution |
|---|---|---:|
| 0 | Normal Departure | 81.06% |
| 1 | Delay / Cancellation | 18.94% |

Normal flights accounted for the majority of records.

This imbalance was considered during model training and evaluation.

### 5.2 Time-Based Analysis

Flight disruption patterns were analyzed according to:

- Monthly flight distributions
- Weekday distributions
- Weekend flight patterns
- Scheduled departure hours

The analysis showed differences in delay rates across weekdays and scheduled departure times.

Friday had a relatively higher delay rate than Tuesday in the analyzed dataset.

Some early-morning time periods showed higher delay rates, although these periods also had relatively small sample sizes.

### 5.3 Airport-Level Analysis

Flight volumes and disruption patterns were examined across different airports.

The analysis included:

- Flight volume by departure airport
- Delay rates by airport
- Airport and scheduled departure hour combinations

### 5.4 Airline-Level Analysis

Airline-level patterns were also examined.

The analysis included:

- Flight volume by airline
- Delay rates by airline
- Airline and departure airport combinations

These analyses helped identify potential patterns in historical flight operations.

## 6. Model Development

Multiple classification models were trained and compared to identify a suitable model for the prediction task.

### 6.1 Models Evaluated

The following models were investigated:

| Model | Purpose |
|---|---|
| Dummy Classifier | Baseline performance |
| Logistic Regression | Linear classification baseline |
| Random Forest | Tree-based ensemble classification |
| Gradient Boosting | Boosting-based classification |
| Voting Classifier | Combined predictions from multiple models |

### 6.2 Baseline Model

A Dummy Classifier using the most frequent class strategy was used as the baseline model.

The baseline model predicted every flight as a normal departure.

Although it achieved approximately 81% accuracy, it failed to identify delayed or cancelled flights.

This demonstrated why accuracy alone is insufficient for evaluating an imbalanced classification problem.

### 6.3 Model Optimization

Additional experiments were conducted to improve classification performance.

**Class Weight Tuning**

Different class weight configurations were evaluated to address class imbalance.

The experiments included:

- `balanced`
- `{0: 1, 1: 1.5}`
- `{0: 1, 1: 2}`

**Threshold Tuning**

Different classification thresholds were tested to investigate the trade-off between precision and recall.

The experiments included thresholds ranging from 0.3 to 0.7, depending on the model and experiment.

**Hyperparameter Optimization**

GridSearchCV was used to optimize Random Forest hyperparameters.

The search included:

| Parameter | Candidate Values |
|---|---|
| n_estimators | 50, 100 |
| max_depth | 15, 20, 25 |
| min_samples_leaf | 2, 5 |

The optimization process used F1-score as the primary scoring metric.

### 6.4 Final Model Selection

Random Forest was selected as the final model candidate based on its overall classification performance and its ability to identify delayed or cancelled flights.

The selection considered:

- Precision
- Recall
- F1-score
- ROC-AUC
- PR-AUC

The final model was chosen by considering the balance between identifying disrupted flights and reducing false positive predictions.

## 7. Model Performance

### Final Model: Random Forest Classifier

The final model was evaluated on the held-out test dataset.

| Evaluation Metric | Performance |
|---|---:|
| Accuracy | Approximately 68% |
| Precision | Approximately 33% |
| Recall | Approximately 68% |
| F1-score | Approximately 45% |
| ROC-AUC | Approximately 0.74 |
| PR-AUC | Approximately 0.42 |

### Performance Analysis

The Random Forest model achieved approximately 68% recall.

This indicates that the model successfully identified a substantial portion of delayed or cancelled flights.

However, precision was approximately 33%, indicating that many flights predicted as disrupted were actually normal departures.

The results demonstrate a trade-off between identifying potentially disrupted flights and minimizing false positive predictions.

Accuracy was not used as the sole evaluation criterion because the dataset contained a significant class imbalance.

### Evaluation Metrics

The following metrics were used to evaluate model performance:

| Metric | Purpose |
|---|---|
| Accuracy | Overall classification correctness |
| Precision | Proportion of predicted disruptions that were actual disruptions |
| Recall | Proportion of actual disruptions correctly identified |
| F1-score | Harmonic mean of precision and recall |
| ROC-AUC | Ability to distinguish between the two classes |
| PR-AUC | Precision-recall performance, particularly relevant to imbalanced datasets |

## 8. Web Application

The trained model was integrated into a Streamlit application.

The application provides two prediction methods.

### 8.1 Introduction

Provides an overview of the project, dataset, prediction process, model performance, limitations, and usage instructions.

### 8.2 Manual Prediction

Users can enter individual flight information through the application.

Required inputs include:

- Airline
- Departure Airport
- Destination Airport
- Flight Category
- Flight Date
- Scheduled Departure Time

The application processes the input and returns a model-generated Delay Score.

### 8.3 CSV Prediction

Users can upload a CSV file containing multiple flight records.

The application generates prediction scores for all valid records and displays the results in a table.

The resulting dataset can be downloaded as a CSV file.

### Input CSV Format

The CSV file must contain the following columns:

| Column | Description | Example |
|---|---|---|
| departure_airport | Departure airport | INC |
| airline | Airline name | 대한항공 |
| flight_date | Flight date (YYYYMMDD) | 20261218 |
| destination | Destination airport | 제주 |
| flight_category | Flight category | 여객 |
| scheduled_departure_time | Scheduled departure time (HH:MM) | 14:30 |

### Prediction Score

The application displays a Delay Score ranging from 0 to 100.

A higher score indicates a greater likelihood of flight delay or cancellation according to the model.

**Note:** The score is a model-generated score and should not be interpreted as an actual calibrated probability.

## 9. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Serialization | Joblib |
| Sparse Data Processing | SciPy |
| Web Application | Streamlit |
| Version Control | Git, GitHub |

## 10. Project Structure

```text
flight-delay-prediction/
│
├── assets/
│   └── airport_banner.jpg
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   └── data_source.md
│
├── models/
│
├── notebooks/
│   ├── EDA.ipynb
│   └── model_experiments.ipynb
│ 
├── src/
│   ├── app.py
│   ├── merge_and_upload_airport_data.py
│   ├── model_loader.py
│   ├── predict.py
│   ├── preprocessing.py
│   ├── train.py
│   │
│   └── pages/
│       ├── introduction.py
│       ├── manual_prediction.py
│       └── csv_prediction.py
│
├── requirements.txt
└── README.md
```

### Main Components

| File | Description |
|---|---|
| app.py | Configures the Streamlit application and page navigation |
| merge_and_upload_airport_data.py | Merges monthly airport flight data and uploads the merged dataset |
| preprocessing.py | Handles data preprocessing and feature engineering |
| train.py | Trains machine learning models and evaluates their performance |
| model_loader.py | Loads the trained model and encoder |
| predict.py | Processes user inputs and generates prediction scores |
| introduction.py | Displays project information and model performance |
| manual_prediction.py | Provides individual flight prediction |
| csv_prediction.py | Provides batch prediction through CSV uploads |

## 11. Installation and Usage

### 11.1 Clone the Repository

```bash
git clone https://github.com/Jseungjin/flight-delay-prediction.git

cd flight-delay-prediction
```

### 11.2 Install Dependencies

```bash
pip install -r requirements.txt
```

### 11.3 Run the Application

```bash
streamlit run src/app.py
```

After running the command, open the local URL provided by Streamlit in your browser.

The trained model and encoder files must be available in the configured model directory before making predictions.

## 12. Limitations

Despite the implementation of the complete machine learning workflow, several limitations remain.

### 12.1 Limited Feature Availability

External factors such as weather conditions, air traffic congestion, and operational disruptions were not included in the current feature set.

These factors may significantly affect actual flight operations.

### 12.2 Class Imbalance

Normal flights significantly outnumber delayed or cancelled flights.

Although class weighting and threshold tuning were investigated, the model still produces a considerable number of false positive predictions.

### 12.3 Prediction Scope

Flight delays and cancellations were combined into a single positive class.

Therefore, the model does not distinguish between delayed flights and cancelled flights.

### 12.4 Evaluation Method

Random train-test splitting was used during model development.

This approach may not fully represent real-world prediction scenarios in which models are applied to future flight records.

### 12.5 Probability Calibration

The prediction scores have not been calibrated as actual probabilities.

Therefore, the output score should be interpreted as a model-generated score rather than a reliable estimate of the actual probability of disruption.

### 12.6 Model Generalization

The model's performance on future flight data has not yet been verified through time-based validation.

Further evaluation is required to assess how well the model generalizes to unseen future flight operations.

## 13. Future Improvements

Several improvements could further enhance the project.

- **External Data Integration:** Incorporate weather conditions, air traffic information, and other operational factors.
- **Time-Based Validation:** Evaluate model performance using chronological data splitting.
- **Precision Improvement:** Reduce false positive predictions while maintaining an acceptable recall.
- **Probability Calibration:** Apply calibration techniques to improve the reliability of prediction probabilities.
- **Model Optimization:** Investigate additional algorithms and optimization strategies.
- **Application Enhancement:** Improve the user interface and deployment environment.

## 14. Conclusion

This project explored the application of machine learning techniques to domestic flight delay and cancellation prediction in South Korea.

Through data collection, preprocessing, exploratory analysis, and model experimentation, a Random Forest classifier was selected as the final model candidate.

The model achieved approximately 68% recall on the test dataset, demonstrating its ability to identify a substantial portion of disrupted flights.

However, the relatively low precision indicates that further improvements are necessary to reduce false positive predictions.

The project also demonstrates the integration of a machine learning model into a Streamlit web application, providing both manual and batch prediction functionality.

Overall, this project provided practical experience in building an end-to-end machine learning application, from raw data processing to model evaluation and deployment.

---

## Author

**Jseungjin**

GitHub: [https://github.com/Jseungjin](https://github.com/Jseungjin)

**Repository:** [flight-delay-prediction](https://github.com/Jseungjin/flight-delay-prediction)
