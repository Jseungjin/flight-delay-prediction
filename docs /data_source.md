# Data Sources

This document describes the data and image sources used in the Flight Delay Prediction project.

## 1. Flight Dataset Information

- **Dataset Name:** 국토교통부_항공기 출도착현황_20250421
- **Provider:** 국토교통부
- **Data Platform:** 공공데이터포털
- **Dataset ID:** 15092485

## 2. Flight Data Source

- **Public Data Portal:** [https://www.data.go.kr/data/15092485/fileData.do](https://www.data.go.kr/data/15092485/fileData.do)
- **Original Source:** [https://www.airportal.go.kr/airport/aircraftInfo.do](https://www.airportal.go.kr/airport/aircraftInfo.do)

## 3. Data Collection

- **Data Format:** Excel (.xlsx)
- **Data Collection Method:** Manual Download
- **Data Collection Period:** December 2025 – November 2026
- **Airports Covered:** 14 domestic airports in South Korea

## 4. Data Usage

This dataset is used for exploratory data analysis, feature engineering, and machine learning model development for domestic flight delay and cancellation prediction.

The original downloaded files are stored in `data/raw/`. Raw data is preserved without modification.

## 5. Banner Image Source

- **File:** `assets/airport_banner.jpg`
- **Platform:** Pixabay
- **Image URL:** [Virgin Airline Sky Flight Air](https://pixabay.com/photos/virgin-airline-sky-flight-air-2721333/)

The image is used as the banner image in the Streamlit application.

## 6. Notes

- Flight data is collected from publicly available sources.
- The original raw data files are preserved separately from processed datasets.
- The banner image is sourced from Pixabay. Please refer to the original image page for its applicable license and usage conditions.
