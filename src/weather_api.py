import sys
import os
import requests
from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit, QPushButton, QLabel, QMessageBox
from PyQt5 import uic


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Load UI_file
        ui_path = os.path.join(os.path.dirname(__file__), 'ui', 'weather_api.ui')
        uic.loadUi(ui_path, self)

        # Find widgets
        self.city_input = self.findChild(QLineEdit, "lineEdit")
        self.submit_button = self.findChild(QPushButton, "pushButton")
        self.city_label = self.findChild(QLabel, "city_label")
        self.temp_label = self.findChild(QLabel, "temp_label")
        self.desc_label = self.findChild(QLabel, "sat_label")

        # Connect button signal
        self.submit_button.clicked.connect(self.fetch_weather)

    def fetch_weather(self):
        city = self.city_input.text().strip()
        if not city:
            self.desc_label.setText("Please enter a city name")
            return

        try:
            base_url = "http://127.0.0.1:8000"
            url = f"{base_url}/weather/{city}"
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            data = response.json()

            required_keys = ["city", "temperature", "description"]
            if not all(key in data for key in required_keys):
                missing_keys = [key for key in required_keys if key not in data]
                self.desc_label.setText("Error: Incomplete response from server")
                QMessageBox.warning(self, "Error", f"Missing keys in response: {missing_keys}")
                return

            self.city_label.setText(f"City: {data['city']}")
            self.temp_label.setText(f"Temperature: {data['temperature']} °C")
            self.desc_label.setText(f"Description: {data['description']}")

        except requests.exceptions.ConnectionError:
            error_msg = "Error: Server is not available"
            self.desc_label.setText(error_msg)
            QMessageBox.warning(self, "Error", error_msg)

        except requests.exceptions.HTTPError:
            error_msg = "Error: City not found or server error"
            self.desc_label.setText(error_msg)
            QMessageBox.warning(self, "Error", error_msg)

        except requests.exceptions.RequestException:
            error_msg = "Error: Failed to connect to the server"
            self.desc_label.setText(error_msg)
            QMessageBox.warning(self, "Error", error_msg)

        except Exception:
            error_msg = "Error: Unexpected issue occurred"
            self.desc_label.setText(error_msg)
            QMessageBox.critical(self, "Error", error_msg)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
