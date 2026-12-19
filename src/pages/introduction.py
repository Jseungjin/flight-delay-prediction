import streamlit as st
from pathlib import Path


# Apply custom CSS styling to the banner image
st.markdown('''
    <style>
    /* Set the banner image size and appearance */
    [data-testid="stImage"] img {
        width: 100%;
        height: 350px;
        object-fit: cover;
        border-radius: 8px;
    }
    </style>''',
    unsafe_allow_html=True
)


# Define the project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Set the path to the banner image
IMAGE_PATH = BASE_DIR / "assets" / "airport_banner.jpg"


# Display the banner image at the top of the page
st.image(
    str(IMAGE_PATH),
    use_container_width=True
)


# Create a centered layout for the main content
left, center, right = st.columns([1, 4, 1])

with center:
    # Display the project title and introduction
    st.title("✈️ Flight Delay Prediction")

    st.subheader(
        "Machine Learning Based Domestic Flight Delay & Cancellation Prediction"
    )

    st.caption(
        "A data-driven approach to understanding domestic flight operations."
    )

    # Separate the introduction from the following section
    st.divider()


    # Introduce the purpose and background of the project
    st.header("About This Project")

    st.write(
        "This project aims to predict domestic flight delays "
        "and cancellations using historical flight operation "
        "data and machine learning techniques.\n"
        "By analyzing historical flight data, this project "
        "explores patterns associated with flight disruptions "
        "and develops a machine learning model to identify "
        "flights that are more likely to experience delays "
        "or cancellations."
    )

    st.divider()


    # Present the main objectives of the project
    st.header("Project Objectives")

    st.markdown("""
    - Analyze historical flight operation data.
    - Identify patterns associated with flight disruptions.
    - Build and evaluate classification models.
    - Deploy the final model through a web application.
    """)

    st.divider()


    # Summarize the dataset used for model development
    st.header("Dataset Overview")

    st.caption("Domestic Flight Operation Dataset")

    # Display the number of flight records and airports
    col1, col2 = st.columns(2)

    with col1:
        st.metric("Flight Records", "474,197")

    with col2:
        st.metric("Airports", "14")

    # Display the data collection period and source
    col3, col4 = st.columns(2)

    with col3:
        st.metric("Data Period", "Dec 2025 – Nov 2026")

    with col4:
        st.metric("Data Source", "MOLIT / Airportal")

    # Specify the target variable used for prediction
    st.markdown("**Prediction Target**")
    st.write("Flight Delay / Cancellation")

    st.divider()
    

    # Describe the overall machine learning workflow
    st.header("Prediction Process")

    # Define the main stages of the project
    steps = [
        ("1. Data Collection", "Collection of domestic flight operation data."),
        ("2. Data Preprocessing", "Handling missing values, removing duplicates, and feature engineering."),
        ("3. Exploratory Data Analysis", "Analyzing flight delay patterns and data distributions."),
        ("4. Model Training & Evaluation", "Training and comparing multiple classification models."),
        ("5. Model Deployment", "Integrating the final model into a Streamlit application.")
    ]

    # Display each stage with its corresponding description
    for title, description in steps:
        st.markdown(f"#### {title}")
        st.write(description)

    st.divider()


    # Present the final Random Forest model performance
    st.header("Model Performance")

    st.caption("Random Forest Classifier | Test Set")

    # Display classification performance metrics
    col5, col6 = st.columns(2)

    with col5:
        st.metric("Accuracy", "68%")
        st.metric("Precision", "33%")
        st.metric("ROC-AUC", 0.74)

    with col6:
        st.metric("Recall", "68%")
        st.metric("F1-score", "45%")
        st.metric("PR-AUC", 0.42)

    # Explain the model's ability to identify delayed or cancelled flights
    st.write("""
    The Random Forest model achieved a recall of approximately 68%.
    However, its precision of approximately 33% indicates that
    some normal flights were incorrectly classified as delayed
    or cancelled.
    """)

    st.divider()


    # Describe the current limitations of the project
    st.header("Limitations")

    # Define the main limitations and their explanations
    limitations = [
        ("Limited Feature Availability",
        "External factors such as weather conditions and air traffic congestion are not included."),

        ("Class Imbalance",
        "Normal flights significantly outnumber delayed or cancelled flights."),

        ("Prediction Scope",
        "Flight delays and cancellations are treated as a single positive class."),

        ("Evaluation Method",
        "Random train-test splitting may not fully reflect future flight prediction scenarios."),

        ("Probability Calibration",
        "Prediction scores have not been calibrated as actual probabilities."),

        ("Model Generalization",
        "The model's performance on future flight data has not yet been verified through time-based validation.")
    ]

    # Display each limitation and its corresponding explanation
    for title, description in limitations:
        st.markdown(f"#### {title}")
        st.write(description)

    st.divider()
    

    # Explain how to use the prediction application
    st.header("How to Use")

    # Describe the manual prediction feature
    st.markdown("#### 1. Manual Prediction")
    st.write(
        "Enter flight information such as airline, departure airport, "
        "destination, date, and scheduled time to get a prediction."
    )

    # Describe the batch prediction feature using CSV files
    st.markdown("#### 2. CSV Prediction")
    st.write(
        "Upload a CSV or Excel file containing flight information "
        "to generate predictions for multiple flights at once."
    )

    # Explain how to download prediction results
    st.markdown("#### 3. Download Results")
    st.write(
        "Download the prediction results as a CSV file "
        "for further analysis."
    )

    # Explain how to interpret the model-generated prediction score
    st.markdown("#### 4. Prediction Score")
    st.write(
        "The Delay Score ranges from 0 to 100. "
        "A higher score indicates a greater likelihood of flight delay "
        "or cancellation."
    )

    # Clarify that the score is not a calibrated probability
    st.caption(
        "Note: The score is a model-generated score, "
        "not an actual probability."
    )
