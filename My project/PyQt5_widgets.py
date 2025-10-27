import sys
import requests
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *


class WeaterApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter city name: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temp_label = QLabel(self)
        self.emoji = QLabel(self)
        self.description = QLabel(self)
        self.initUI()


    def initUI(self):
        self.setWindowTitle("Weather App")

        vbox = QVBoxLayout()

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temp_label)
        vbox.addWidget(self.emoji, alignment=Qt.AlignCenter)
        vbox.addWidget(self.description)

        self.setLayout(vbox)

        self.temp_label.setAlignment(Qt.AlignCenter)
        self.emoji.setAlignment(Qt.AlignCenter)
        self.description.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.city_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temp_label.setObjectName("temp_label")
        self.emoji.setObjectName("emoji")
        self.description.setObjectName("description")

        self.setStyleSheet("""
            QLabel, QPushButton{
                font-family: calibri;
            }
            QLabel#city_label{
                font-size: 30px;
            }
            QLineEdit#city_input{
                font-size: 25px;
                font-weight: bold;
            }
            QPushButton#get_weather_button{
                font-size: 20px;
                font-weight: bold;
            }
            QLabel#temp_label{
                font-size: 75px;
            }
            QLabel#emoji{
                font-size: 100px;
                font-family: Segoe UI emoji;
            }
            QLabel#description{
                font-size: 50px;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        api_key = "6868733d40b2e5c57c904e8be9f33efc"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)

        except requests.exceptions.HTTPError as e:
            status_code = e.response.status_code

            if status_code == 400:
                message = "Bad request: check your input"
            elif status_code == 401:
                message = "Unauthorized: invalid API key"
            elif status_code == 403:
                message = "Forbidden: you don't have access"
            elif status_code == 404:
                message = "City not found"
            elif status_code == 500:
                message = "Server error: try again later"
            elif status_code == 501:
                message = "Not implemented: server issue"
            elif status_code == 503:
                message = "Service unavailable: try later"
            elif status_code == 504:
                message = "Gateway timeout"
            else:
                message = f"HTTP Error: {status_code}"

            self.temp_label.setText(message)
            self.temp_label.setStyleSheet("font-size: 30px;")
            self.emoji.clear()
            self.description.clear()

        except requests.exceptions.RequestException as e:
            message = f"Network error:\n{str(e)}"
            self.temp_label.setText(message)
            self.emoji.clear()
            self.description.clear()


    def display_weather(self, data):
        # Temperature
        self.temp_label.setStyleSheet("font-size: 75px;")
        temp_c = data["main"]["temp"]
        self.temp_label.setText(f"{temp_c:.1f}° C")
        print(data)

        # Description
        weather_des = data["weather"][0]["description"]
        self.description.setText(weather_des.capitalize())

        # Emojis

        weather_main = data["weather"][0]["description"]

        pixmap = QPixmap("sunny.png")
        self.emoji.setPixmap(pixmap.scaled(100, 100, Qt.KeepAspectRatio))
        self.emoji.setFixedSize(120, 120)
        self.emoji.setAlignment(Qt.AlignCenter)


        if weather_main == "clear sky":
            self.emoji.setPixmap(QPixmap("weather/sunny.png").scaled(100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        elif weather_main == "Clouds":
            self.emoji.setPixmap(QPixmap("weather/cloud.png").scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        elif weather_main == "overcast clouds":
            self.emoji.setPixmap(QPixmap("weather/cloud.png").scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        elif weather_main == "broken clouds":
            self.emoji.setPixmap(QPixmap("weather/cloud.png").scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        elif weather_main == "scattered clouds":
            self.emoji.setPixmap(QPixmap("weather/cloud.png").scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        elif weather_main == "Rain":
            self.emoji.setPixmap(QPixmap("weather/rain.png").scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        elif weather_main == "moderate rain":
            self.emoji.setPixmap(QPixmap("weather/rain (1).png").scaled(120,120, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        elif weather_main == "Snow":
            self.emoji.setPixmap(QPixmap("weather/snow.png").scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        elif weather_main == "Thunderstorm":
            self.emoji.setPixmap(QPixmap("weather/thunderstorm.png").scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        elif weather_main == "mist":
            self.emoji.setPixmap(QPixmap("weather/mist.png").scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        elif weather_main == "haze":
            self.emoji.setPixmap(QPixmap("weather/fog.png").scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        elif weather_main == "Dust":
            self.emoji.setPixmap(QPixmap("weather/mist.png").scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation))


    def display_error(self, message):
        pass


if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeaterApp()
    weather_app.show()
    sys.exit(app.exec_())
