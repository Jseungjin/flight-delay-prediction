
# ==========================================
# 1. Library Import
# ==========================================

import pandas as pd
import joblib

from preprocessing import create_features, sin_cos_encoder, combine_features


# ==========================================
# 2. Load Model and Encoder
# ==========================================

def load_model_and_encoder(model_path, encoder_path):

    # Load the trained Random Forest model
    model = joblib.load(model_path)

    # Load the fitted One-Hot Encoder
    encoder = joblib.load(encoder_path)

    # Return the loaded model and encoder
    return model, encoder


# ==========================================
# 3. Prepare Input Data
# ==========================================

def create_input_dataframe(
    departure_airport,
    airline,
    flight_date,
    destination,
    flight_category,
    scheduled_departure_time
):
    # Create a DataFrame from the manually entered flight information
    input_dataframe = pd.DataFrame({
        'departure_airport': [departure_airport],
        'airline': [airline],
        'flight_date': [flight_date],
        'destination': [destination],
        'flight_category': [flight_category],
        'scheduled_departure_time': [scheduled_departure_time]
    })

    # Return the input DataFrame
    return input_dataframe


def read_csv_file(file_path):

    # Load flight information from a CSV file
    df = pd.read_csv(file_path)

    # Return the loaded DataFrame
    return df


def encode_categorical_features(dataset, encoder, categorical_features):

    # Apply the previously fitted One-Hot Encoder to categorical features
    # Use transform() instead of fit_transform() to maintain the training encoding structure
    dataset_encoded = encoder.transform(
        dataset[categorical_features]
    )

    # Return the encoded categorical features
    return dataset_encoded


# ==========================================
# 4. Feature Engineering and Preprocessing
# ==========================================

def preprocessing(dataset, encoder):

    # Create time-based features using the original flight information
    # Use copy() to prevent modifications to the original input DataFrame
    dataset_featured = create_features(dataset.copy())

    # Remove the original date column because it is not used as a model feature
    dataset_featured = dataset_featured.drop(
    columns=["flight_date"]
    )

    # Define categorical features for One-Hot Encoding
    categorical_columns = [
        "departure_airport",
        "airline",
        "destination",
        "day_of_the_week",
        "flight_category"
    ]

    # Apply One-Hot Encoding to categorical features
    encoded_features = encode_categorical_features(
        dataset_featured,
        encoder,
        categorical_columns
    )

    # Apply cyclical encoding to the month and hour features
    # Convert periodic values into sine and cosine features
    sin_cos_encoder(dataset_featured, "month", 12)
    sin_cos_encoder(dataset_featured, "hour", 24)

    # Define numerical features used by the model
    numerical_features = [
        "is_weekend",
        "month_sin",
        "month_cos",
        "hour_sin",
        "hour_cos"
    ]

    # Combine encoded categorical features and numerical features
    # Maintain the same feature structure used during model training
    preprocessed_dataset = combine_features(
        dataset_featured,
        encoded_features,
        numerical_features
    )

    # Return the final preprocessed data
    return preprocessed_dataset


# ==========================================
# 5. Make Predictions
# ==========================================

def predict(model, dataset):

    # Calculate the probability of class 1 (delayed or canceled flight)
    predictions = model.predict_proba(dataset)[:, 1]

    # Convert probabilities into percentages and round to two decimal places
    return (predictions * 100).round(2)


# ==========================================
# 6. Predict from Manual Input
# ==========================================

def predict_from_manual_input(
    model,
    encoder,
    departure_airport,
    airline,
    flight_date,
    destination,
    flight_category,
    scheduled_departure_time
):

    # Convert manually entered flight information into a DataFrame
    dataset = create_input_dataframe(
        departure_airport,
        airline,
        flight_date,
        destination,
        flight_category,
        scheduled_departure_time
    )

    # Apply the same preprocessing steps used during model training
    preprocessed_dataset = preprocessing(dataset, encoder)

    # Predict the probability of flight delay or cancellation
    predictions = predict(model, preprocessed_dataset)

    # Return prediction probabilities as percentages
    return predictions


# ==========================================
# 7. Predict from CSV
# ==========================================

def predict_from_csv(model, encoder, file_path):


    # Load flight information from the CSV file
    dataset = read_csv_file(file_path)

    # Apply the same preprocessing steps used during model training
    preprocessed_dataset = preprocessing(dataset, encoder)

    # Predict the probability of flight delay or cancellation
    predictions = predict(model, preprocessed_dataset)

    # Return prediction probabilities as percentages
    return predictions

from pathlib import Path
import joblib


# Set project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define model and encoder paths
MODEL_PATH = BASE_DIR / "models" / "final_model.pkl"
ENCODER_PATH = (
    BASE_DIR / "data" / "processed" / "preprocessed" / "encoder.pkl"
)

# Load model and encoder
model = joblib.load(MODEL_PATH)
encoder = joblib.load(ENCODER_PATH)

print("Model loaded successfully.")
print("Encoder loaded successfully.")

# Test prediction using manual input
manual_prediction = predict_from_manual_input(
    model,
    encoder,
    departure_airport="실제 공항명",
    airline="실제 항공사명",
    flight_date="20261215",
    destination="실제 도착지",
    flight_category="여객",
    scheduled_departure_time="14:30"
)

print("Manual Prediction:")
print(manual_prediction)

# Define CSV file path
CSV_PATH = BASE_DIR / "data" / "processed" / "test_input.csv"

# Test prediction using CSV input
csv_predictions = predict_from_csv(
    model,
    encoder,
    CSV_PATH
)

print("CSV Predictions:")
print(csv_predictions)