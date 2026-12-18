
# ==========================================
# 1. Library Import
# ==========================================

import pandas as pd
import numpy as np
import os
import joblib
from pathlib import Path

# One-Hot Encoding and Train/Test Split
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split

# Sparse Matrix Utilities
from scipy.sparse import hstack, csr_matrix, save_npz


# ==========================================
# 2. Load Data
# ==========================================

def load_data(data_url):
    # Load the CSV file into a Pandas DataFrame
    dataset = pd.read_csv(data_url)

    return dataset


# ==========================================
# 3. Data Cleaning
# ==========================================

def remove_duplicates(dataset):
    # Check whether duplicate rows exist
    if dataset.duplicated().sum() > 0:

        # Remove duplicate rows
        dataset = dataset.drop_duplicates()

    return dataset


def rename_data(dataset):
    # Rename the original Korean column names to English
    dataset = dataset.rename(columns={
        "출발/도착": "departure_or_arrival",
        "편명": "flight_name",
        "공항명": "departure_airport",
        "항공사": "airline",
        "일자": "flight_date",
        "도착지": "destination",
        "출발시간": "actual_departure_time",
        "구분": "flight_category",
        "계획시간": "scheduled_departure_time",
        "예상시간": "estimated_departure_time",
        "상태": "status",
        "지연원인": "delay_reason"
    })

    return dataset


def drop_unused_columns(dataset):
    # Remove columns that will not be used for model training
    # Exclude information that is unavailable at prediction time
    dataset.drop(columns=[
        "departure_or_arrival",
        "flight_name",
        "scheduled_departure_time",
        "estimated_departure_time",
        "delay_reason"
    ], inplace=True)

    # Remove rows with missing airline or destination information
    dataset.dropna(subset=[
        "airline",
        "destination"
    ], inplace=True)

    return dataset


# ==========================================
# 4. Feature Engineering
# ==========================================

def create_features(dataset):

    # Define weekday names using English abbreviations
    day_of_the_week = [
        "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"
    ]

    # Convert the date column from YYYYMMDD to datetime format
    dataset["flight_date"] = pd.to_datetime(
        dataset["flight_date"].astype(str),
        format="%Y%m%d"
    )


    # Convert the scheduled departure time to datetime format
    dataset["scheduled_departure_time"] = pd.to_datetime(
        dataset["scheduled_departure_time"].astype(str),
        format="%H:%M"
    )

    # Extract the month from the flight date
    dataset["month"] = dataset["flight_date"].dt.month

    # Extract the weekday from the flight date
    # weekday() returns 0 for Monday and 6 for Sunday
    dataset["day_of_the_week"] = dataset[
        "flight_date"
    ].dt.weekday.map(lambda x: day_of_the_week[x])

    # Extract the scheduled departure hour
    dataset["hour"] = dataset[
        "scheduled_departure_time"
    ].dt.hour

    # Create a binary feature indicating whether the flight is scheduled on a weekend
    # Saturday and Sunday are represented as 1, while weekdays are represented as 0
    dataset["is_weekend"] = dataset[
        "day_of_the_week"
    ].isin(["Sat", "Sun"]).astype(int)

    return dataset


# ==========================================
# 5. Target Variable Creation
# ==========================================

def create_target(dataset):

    # Convert flight status into a binary target variable
    # Departure: 0 (On-time operation)
    # Delay: 1 (Delayed operation)
    # Cancellation: 1 (Cancelled operation)
    dataset["target"] = dataset["status"].map({
        "출발": 0,
        "지연": 1,
        "취소": 1
    })

    # Remove rows with missing target values
    # This includes diverted flights and records with missing status
    dataset.dropna(subset=["target"], inplace=True)

    # Convert the target variable to integer type
    dataset["target"] = dataset["target"].astype(int)

    # Remove the original status column after creating the target
    dataset.drop(columns=["status"], inplace=True)

    return dataset


# ==========================================
# 6. Train / Test Split
# ==========================================

def split_data(dataset, testsize):

    # Split the dataset into training and testing sets
    flight_train_set, flight_test_set = train_test_split(
        dataset,
        test_size=testsize,
        random_state=42,

        # Maintain approximately the same target distribution
        # in both training and testing sets
        stratify=dataset["target"]
    )

    return flight_train_set, flight_test_set


def split_X_y(dataset):

    # Separate input features (X) from the target variable
    # Keep flight_date in the original dataset for temporal analysis,
    # but exclude it from model input features
    X = dataset.drop(columns=[
        "target",
        "flight_date",
        "actual_departure_time"
    ])

    # Extract the target variable (y)
    y = dataset["target"]

    return X, y


# ==========================================
# 7. Cyclical Feature Encoding
# ==========================================

def sin_cos_encoder(dataset, column, max_val):

    # Apply Sin/Cos transformation to represent cyclical features
    # This captures the cyclical relationship between values,
    # such as December and January or 23:00 and 00:00
    dataset[column + "_sin"] = np.sin(
        2 * np.pi * dataset[column] / max_val
    )

    dataset[column + "_cos"] = np.cos(
        2 * np.pi * dataset[column] / max_val
    )

    # Remove the original column after encoding
    dataset.drop(columns=column, inplace=True)


# ==========================================
# 8. One-Hot Encoding
# ==========================================

def encode_features(X_train, X_test, categorical_columns):

    # Initialize the One-Hot Encoder
    # Ignore categories that were not present during training
    encoder = OneHotEncoder(
        handle_unknown="ignore"
    )

    # Fit the encoder on the training data and transform it
    X_train_encoded = encoder.fit_transform(
        X_train[categorical_columns]
    )

    # Transform the test data using the encoder fitted on training data
    # Do not fit the encoder on test data to prevent data leakage
    X_test_encoded = encoder.transform(
        X_test[categorical_columns]
    )

    # Return the encoded datasets and the fitted encoder
    return X_train_encoded, X_test_encoded, encoder


# ==========================================
# 9. Feature Combination
# ==========================================

def combine_features(dataset, encoded_dataset, numeric_columns):

    # Extract numerical features and convert them to float64
    # Convert the numerical data into a CSR sparse matrix
    numeric_data = csr_matrix(
        dataset[numeric_columns].to_numpy(dtype=np.float64)
    )

    # Combine One-Hot Encoded features and numerical features horizontally
    # Return the result in CSR format for memory efficiency
    return hstack(
        [encoded_dataset, numeric_data],
        format="csr"
    )


# ==========================================
# 10. Preprocessing Pipeline
# ==========================================

def preprocess_data(data_url):

    # Load the original dataset
    dataset = load_data(data_url)

    # Remove duplicate rows
    dataset = remove_duplicates(dataset)

    # Rename column names to English
    dataset = rename_data(dataset)

    # Create date and time-based features
    dataset = create_features(dataset)

    # Create the target variable
    dataset = create_target(dataset)

    # Remove unused columns and handle missing values
    dataset = drop_unused_columns(dataset)


    # Split the dataset into training and testing sets
    flight_train_set, flight_test_set = split_data(
        dataset,
        0.2
    )

    # Separate input features (X) and target values (y) for training
    X_train, y_train = split_X_y(flight_train_set)

    # Separate input features (X) and target values (y) for testing
    X_test, y_test = split_X_y(flight_test_set)


    # Define categorical columns for One-Hot Encoding
    categorical_columns = [
        "departure_airport",
        "airline",
        "destination",
        "day_of_the_week",
        "flight_category"
    ]

    # Apply One-Hot Encoding to training and testing data
    X_train_encoded, X_test_encoded, encoder = encode_features(
        X_train,
        X_test,
        categorical_columns
    )


    # Apply cyclical encoding to the month feature
    sin_cos_encoder(X_train, "month", 12)
    sin_cos_encoder(X_test, "month", 12)

    # Apply cyclical encoding to the scheduled departure hour
    sin_cos_encoder(X_train, "hour", 24)
    sin_cos_encoder(X_test, "hour", 24)


    # Combine encoded categorical features and numerical features
    # to create the final training dataset
    X_train_final = combine_features(
        X_train,
        X_train_encoded,
        [
            "is_weekend",
            "month_sin",
            "month_cos",
            "hour_sin",
            "hour_cos"
        ]
    )

    # Combine encoded categorical features and numerical features
    # to create the final testing dataset
    X_test_final = combine_features(
        X_test,
        X_test_encoded,
        [
            "is_weekend",
            "month_sin",
            "month_cos",
            "hour_sin",
            "hour_cos"
        ]
    )


    # Verify that the number of feature rows matches the target length
    assert X_train_final.shape[0] == len(y_train)
    assert X_test_final.shape[0] == len(y_test)

    # Verify that training and testing data have the same number of features
    assert X_train_final.shape[1] == X_test_final.shape[1]


    # Return the final preprocessed datasets and fitted encoder
    return X_train_final, X_test_final, y_train, y_test, encoder


# ==========================================
# 11. Save Preprocessed Data
# ==========================================

def save_preprocessed_data(
    X_train,
    X_test,
    y_train,
    y_test,
    encoder,
    save_path
):

    # Create the output directory if it does not already exist
    # exist_ok=True prevents an error if the directory already exists
    os.makedirs(save_path, exist_ok=True)

    # Save training and testing feature matrices in sparse format
    save_npz(f"{save_path}/X_train.npz", X_train)
    save_npz(f"{save_path}/X_test.npz", X_test)

    # Save training and testing target arrays in NumPy format
    np.save(f"{save_path}/y_train.npy", y_train.to_numpy())
    np.save(f"{save_path}/y_test.npy", y_test.to_numpy())

    # Save the fitted One-Hot Encoder object
    joblib.dump(encoder, f"{save_path}/encoder.pkl")


# ==========================================
# 12. Main Execution
# ==========================================

if __name__ == "__main__":

    # Set project paths based on the current script location
    BASE_DIR = Path(__file__).resolve().parent.parent

    # URL of the original dataset stored on GitHub
    data_url = (
        "https://raw.githubusercontent.com/"
        "Jseungjin/flight-delay-prediction/main/"
        "data/processed/merged_airport_data.csv"
    )

    # Execute the preprocessing pipeline
    X_train, X_test, y_train, y_test, encoder = preprocess_data(
        data_url
    )

    # Set the output directory for preprocessed data
    SAVE_PATH = (
        BASE_DIR / "data" / "processed" / "preprocessed"
    )

    # Save the preprocessed datasets and fitted encoder
    save_preprocessed_data(
        X_train,
        X_test,
        y_train,
        y_test,
        encoder,
        SAVE_PATH
    )
