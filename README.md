# Weather API & PyQt5 Application

A simple weather application that fetches live weather data using **OpenWeatherMap API** and displays it in a graphical user interface (GUI) built with **PyQt5**. The backend is built with **FastAPI** for fast and efficient handling of weather data requests.

---


## Features:
- **FastAPI Backend:** Fetches weather data from OpenWeatherMap API.
- **PyQt5 GUI:** Allows users to input a city name and view live weather details including temperature, description, and city name.
- **Error Handling:** Comprehensive error messages for connection issues or invalid inputs.
- **Cross-platform Compatibility:** Ready for deployment across various platforms.


---

## Project Structure:
project_name/
│
├── .idea/ # IDE settings (PyCharm)
├── pycache/ # Python bytecode files
├── assets/ # Images, icons, and other assets
├── src/ # Core project code
│
├── ui/ # UI files (e.g., .ui for PyQt5)
├── .gitignore # Git ignore file
├── LICENSE # Project license
├── requirements.txt # Dependencies for the project
└── main.py # Main entry point for the application


---

## Screenshots:

![Weather API Screenshot](assets/screenshot.png)

---

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/weather-api-pyqt5.git
   cd weather-api-pyqt5
Install the required dependencies:


pip install -r requirements.txt
Set up your OpenWeatherMap API key by adding it to the .env file:

OPENWEATHERMAP_API_KEY="your_api_key_here"
Run the FastAPI backend:


uvicorn main:app --reload
Run the PyQt5 application:

python weather_api.py

---

## License
This project is licensed under the MIT License - see the LICENSE file for details.



