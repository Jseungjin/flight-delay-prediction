import streamlit as st

# Configure the application page settings
st.set_page_config(
    page_title="Flight Delay Prediction",
    page_icon="✈️"
)


# Apply custom CSS styling to the main content area
st.markdown(
    """
    <style>

    /* Expand the main content area and remove the top padding */
    [data-testid="stMainBlockContainer"] {
        max-width: 100%;
        padding-top: 0rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# Register the Introduction page
introduction_page = st.Page(
    "pages/introduction.py",
    title="Introduction"
)


# Register the CSV Prediction page
csv_page = st.Page(
    "pages/csv_prediction.py",
    title="CSV Prediction"
)


# Register the Manual Prediction page
manual_page = st.Page(
    "pages/manual_prediction.py",
    title="Manual Prediction"
)


# Configure page navigation and hide the default navigation menu
navigation = st.navigation(
    [introduction_page, csv_page, manual_page],
    position="hidden"
)


# Configure the sidebar menu
st.sidebar.title(":material/analytics: Menu")
st.sidebar.caption("Domestic Flight Delay Prediction")


# Add a navigation link to the Introduction page
st.sidebar.page_link(
    introduction_page,
    label="Introduction",
    icon=":material/menu_book:"
)


# Add a navigation link to the CSV Prediction page
st.sidebar.page_link(
    csv_page,
    label="CSV Prediction",
    icon="📁"
)


# Add a navigation link to the Manual Prediction page
st.sidebar.page_link(
    manual_page,
    label="Manual Prediction",
    icon="✏️"
)


# Run the selected page
navigation.run()
