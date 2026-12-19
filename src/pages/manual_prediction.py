import streamlit as st
from predict import predict_from_manual_input
from model_loader import load_model_and_encoder


# Load the trained model and preprocessing encoder
model, encoder = load_model_and_encoder()


# Create a centered layout for the page content
left, center, right = st.columns([1, 4, 1])

with center:
    # Add spacing at the top of the page
    st.space()

    # Display the page title and description
    st.title("✏️ Manual Prediction")
    st.subheader("Enter your flight details.")

    # Get the airline name from the user
    airline = st.text_input(
        "Airline",
        placeholder="Enter airline name (In Korean) (e.g. 대한항공)"
    ).strip()

    # Define available departure airports and their model input values
    airport_options = {
        "인천국제공항 (INC)" : "인천",
        "김포국제공항 (GMP)" : "김포",
        "제주국제공항 (CJU)" : "제주",
        "김해국제공항 (PUS)" : "김해",
        "대구국제공항 (TAE)" : "대구",
        "청주국제공항 (CJJ)" : "청주",
        "양양국제공항 (YNY)" : "양양",
        "광주공항 (KWJ)" : "광주",
        "여수공항 (RSU)" : "여수",
        "울산공항 (USN)" : "울산",
        "포항경주공항 (KPO)" : "포항경주",
        "사천공항 (HIN)" : "사천",
        "군산공항 (KUV)" : "군산",
        "원주공항 (WJU)" : "원주"
    }

    # Define flight categories and their corresponding model input values
    category_options = {
        "화물 (Cargo)": "화물",
        "여객 (Passenger)": "여객"
    }

    # Create two columns for departure airport and destination inputs
    col_departure_airport, col_destination = st.columns(2)

    with col_departure_airport:
        # Allow the user to select a departure airport
        departure_airport = st.selectbox(
            "Departure Airport",
            list(airport_options.keys())
        )

    with col_destination:
        # Get the destination airport name from the user
        destination = st.text_input(
            "Destination Airport",
            placeholder="Enter airport name (In Korean) (e.g. 제주)"
        ).strip()

    # Convert the selected airport label into the value expected by the model
    departure_airport_for_model = airport_options[departure_airport]

    # Allow the user to select the flight category
    flight_category = st.selectbox(
        "Flight Category",
        ["화물 (Cargo)", "여객 (Passenger)"]
    )

    # Convert the selected category into the value expected by the model
    flight_category_for_model = category_options[flight_category]

    # Create two columns for flight date and scheduled departure time
    col_flight_date, col_scheduled_departure_time = st.columns(2)

    with col_flight_date:
        # Get the scheduled flight date from the user
        flight_date = st.date_input(
            "Flight Date"
        )

    with col_scheduled_departure_time:
        # Get the scheduled departure time from the user
        scheduled_departure_time = st.time_input(
            "Scheduled Departure Time"
        )

    # Start prediction when the user clicks the Predict button
    if st.button("Predict"):

        # Validate the required text inputs
        if not airline.strip() or not destination.strip():
            st.warning("Please check your input.")

        else:
            try:
                # Generate a prediction score using the trained model
                prediction = predict_from_manual_input(
                    model,
                    encoder,
                    departure_airport_for_model,
                    airline,
                    flight_date,
                    destination,
                    flight_category_for_model,
                    scheduled_departure_time
                )

                # Display the model-generated delay score
                st.metric(
                    "Delay Score",
                    f"{prediction[0]}"
                )

                st.caption(
                    "A higher score indicates a greater likelihood of flight delay "
                    "or cancellation. This score is not an actual probability."
                )

                # Notify the user that prediction was successful
                st.success("Prediction complete!")

            except Exception as e:
                # Display an error message if prediction fails
                st.error(f"An error occurred: {e}")
