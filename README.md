# Automated Weather Data Fetcher (Python & REST API)

A Python script that interacts with the OpenWeatherMap REST API to retrieve, parse, and display real-time weather metrics for specified cities.

## Key Features & Business Analysis Concepts
* **HTTP Status Code Validation:** Checks status codes (`200 OK`, `401 Unauthorized`, `404 Not Found`) prior to parsing payload data.
* **JSON Parsing:** Extracts target parameters (`temp`, `humidity`, `weather description`) from raw API JSON payloads.
* **Dynamic Requests:** Sends parameterized queries for specific location names and metric unit conversions.

## Tech Stack
* **Language:** Python 3
* **Libraries:** `requests`
* **API:** OpenWeatherMap REST API (`/data/2.5/weather`)

## Execution
1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/python-weather-api-fetcher.git](https://github.com/YOUR_USERNAME/python-weather-api-fetcher.git)
