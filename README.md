# Weather App (Python CLI)

A small command-line program that shows the current weather for any city, using the [OpenWeatherMap API](https://openweathermap.org/api).

You type a city name. The app finds the city’s coordinates, fetches its current weather and prints the result.

## Features

- Search by city name
- Latitude and longitude of the city
- Current, minimum and maximum temperature in °C
- Humidity percentage
- Error messages for unknown cities and failed API requests
- API key kept out of the source code using a `.env` file

## How It Works

```
City name ──► Geocoding API ──► Latitude & longitude ──► Current Weather API ──► Output
```

| Step | Endpoint | Purpose |
|------|----------|---------|
| 1 | `/geo/1.0/direct` | Converts a city name into coordinates |
| 2 | `/data/2.5/weather` | Returns the current weather for those coordinates |

If either step fails, the program shows a message and stops.

## Prerequisites

- Python 3.6 or newer
- A free [OpenWeatherMap](https://home.openweathermap.org/users/sign_up) account and API key
- An internet connection

## Installation

1. **Clone the repository** (replace the placeholders with your own details):

   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. **Create a virtual environment** (recommended):

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install the dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API key.** Create a file named `.env` in the project folder:

   ```env
   API_KEY=your_openweathermap_api_key
   ```

> **Important:** Never commit your `.env` file. Add `.env` to your `.gitignore`. A new API key may take a few hours to become active.

## Usage

Run the script (replace `main.py` if your file has a different name):

```bash
python main.py
```

Enter a city when asked. To be more specific, add a country code, for example `London,GB`.

### Example Output

The values below are for illustration only.

```text
Welcome to the Weather App!
Enter the city name: London
Fetching weather data...

Geographical data fetched successfully!
Latitude of London:51.5073 
Longitude of London:-0.1276 

Weather data fetched successfully!
Temperature of min London:12.8 
Temperature of max London:15.6 
Temperature of London:14.2 
Humidity of London:72 
```

> **Note:** `temp_min` and `temp_max` describe the variation observed across the area at the current time. They are not the day’s forecast low and high.

## Code Overview

| Function | Input | Returns |
|----------|-------|---------|
| `geoinfo(city)` | City name | List of matching locations (limited to 1), or `None` if the request fails |
| `get_weather_data(geo_data)` | Result of `geoinfo` | Dictionary of current weather data, or `None` if the request fails |

## Troubleshooting

| Message or error | Likely cause | Fix |
|------------------|--------------|-----|
| `City not found or geographical request failed.` | Misspelled or unknown city | Check the spelling or add a country code |
| `Error fetching geographical data.` | API key is missing, wrong or not yet active, or the request was rejected | Check the `.env` file or wait for activation |
| `Error fetching weather data.` | The weather request failed | Try again later and check your API key |
| `ModuleNotFoundError` | Dependencies not installed | Run `pip install -r requirements.txt` |
| `ConnectionError` | No internet connection | Check your network |

## Known Limitations and Future Improvements

- [ ] Handle network errors without a traceback
- [ ] Add request timeouts
- [ ] Use HTTPS for API requests
- [ ] Avoid repeated error messages when a request fails
- [ ] Show units next to each value
- [ ] Add a multi-day forecast

## Contributing

Suggestions and improvements are welcome. Fork the repository, create a branch, commit your changes and open a pull request.
