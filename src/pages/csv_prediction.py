import streamlit as st
import pandas as pd
from predict import predict_from_csv
from model_loader import load_model_and_encoder


# Load the trained model and preprocessing encoder
model, encoder = load_model_and_encoder()


# Create a centered layout for the page content
left, center, right = st.columns([1, 4, 1])

with center:
    # Add spacing at the top of the page
    st.space()

    # Display the page title and description
    st.title("📁 File(CSV) Prediction")
    st.subheader("Upload your flight details file.")

    # Allow users to upload a CSV file
    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    # Provide an example of the required CSV input format
    with st.expander("View CSV Input Example"):
        st.markdown("**Example csv file**")

        example_csv = """
    departure_airport,airline,flight_date,destination,flight_category,scheduled_departure_time
    INC,대한항공,20261218,제주,여객,14:30
    GMP,아시아나항공,20261218,부산,여객,09:00
        """

        # Display the example CSV structure
        st.code(example_csv, language="csv")

        # Explain the required date and time formats
        st.caption(
            "Date format: YYYYMMDD | Time format: HH:MM"
        )

    # Start prediction when the user clicks the Predict button
    if st.button("Predict"):

        # Check whether a file has been uploaded
        if not uploaded_file:
            st.warning("Please upload your CSV file.")

        else:
            try:
                # Read the uploaded CSV file into a DataFrame
                dataset = pd.read_csv(uploaded_file)

                # Generate prediction scores using the trained model
                prediction = predict_from_csv(
                    model,
                    encoder,
                    uploaded_file
                )

                # Add prediction scores to the original dataset
                dataset["prediction_score"] = prediction

                # Convert the prediction results into CSV format
                # Use UTF-8 with BOM to support Korean characters in Excel
                csv_data = dataset.to_csv(
                    index=False
                ).encode("utf-8-sig")

                # Display the prediction results
                st.subheader("Prediction Results")

                # Provide a button to download the prediction results
                st.download_button(
                    label="Download Results",
                    data=csv_data,
                    file_name="prediction_results.csv",
                    mime="text/csv"
                )

                # Display the dataset with prediction scores
                st.dataframe(dataset)

                # Notify the user that prediction was successful
                st.success("Prediction complete!")

            except Exception as e:
                # Display an error message if prediction fails
                st.error(f"An error occurred: {e}")
