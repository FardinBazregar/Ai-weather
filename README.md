# AI Weather Prediction

A simple Python-based weather prediction application that fetches real-time weather data and provides weather analysis based on temperature and wind speed conditions.

## Features

- Fetches current weather data using the Open-Meteo API
- Takes latitude and longitude as input
- Provides temperature and wind speed information
- Analyzes weather conditions and gives suggestions
- User-friendly command-line interface

## Requirements

- Python 3.x
- `requests` library

## Installation

1. Clone this repository or download the files
2. Install the required package:
```bash
pip install requests
```

## Usage

Run the program using Python:
```bash
python ml_weather.py
```

When prompted:
1. Enter the latitude of the location
2. Enter the longitude of the location

The program will display:
- Current temperature
- Current wind speed
- Weather analysis and suggestions

## How it Works

The application:
1. Takes geographical coordinates (latitude and longitude) as input
2. Fetches weather data from the Open-Meteo API
3. Analyzes the weather conditions based on:
   - Temperature thresholds
   - Wind speed measurements
4. Provides appropriate weather suggestions

## API Used

This project uses the [Open-Meteo Weather API](https://open-meteo.com/), which is a free and open-source weather API.

## Contributing

Feel free to fork this repository and submit pull requests to contribute to this project.

## License

This project is open source and available under the MIT License.