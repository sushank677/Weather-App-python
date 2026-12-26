# creating Weather app using python
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
import requests
from PyQt5.QtCore  import Qt
from PyQt5.QtGui import  QIcon, QPixmap


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        self.city_label = QLabel("ENTER YOUR CITY NAME: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("GET WEATHER", self)
        self.temperature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)

        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")
        self.setWindowIcon(QIcon("jackie.jpg"))


        pixmap = QPixmap("b2g.jpg")

        self.bg_label = QLabel(self)
        self.bg_label.setPixmap(pixmap)
        self.bg_label.setGeometry(self.rect())
        self.bg_label.setScaledContents(True)
        self.bg_label.lower()

        vbox = QVBoxLayout()

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
                           QLabel, QPushButton{
                           font-family: calibiri;

                           }
                           QLabel#city_label{
                           font-size: 40px;
                           font-weight: bold;
                           }

                           QLineEdit#city_input{
                           font-size: 40px;
                           }

                           QPushButton#get_weather_button{
                           font-size: 30px;
                           font-weight: bold;}
                           
                           QLabel#temperature_label{
                           font-size: 75px;}
                           
                           QLabel#emoji_label{
                           font-size: 100px;
                           font-family: Segoe UI emoji;}
                           
                           QLabel#description_label{
                           font-size: 50px;
                           }""")

        self.get_weather_button.clicked.connect(self.get_weather)

    def resizeEvent(self, event):
        self.bg_label.setGeometry(self.rect())
        super().resizeEvent(event)
        


    def get_weather(self):

        api_key = "USE YOUR OWN API KEY FROM (https://openweathermap.org/)"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        try: 
         response = requests.get(url)
         response.raise_for_status()
         data = response.json()

         if data["cod"] == 200:
             self.display_weather(data)

        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad request:\n Please Check your input")
                case 401:
                     self.display_error("Unauthorized:\n INVALID API KEY")
                
                case 403:
                     self.display_error("Forbidden:\n Access is denied")

                case 404:
                    self.display_error("Not Found:\n City not found")

                case 500:
                    self.display_error("Internal Server Error:\n Please try again later")

                case 502:
                    self.display_error("Bad Gateway:\n Invalid response from the server")

                case 503:
                    self.display_error("Service Unavailable:\n Server is down")

                case 504:
                   self.display_error("Gateway Timeout:\n No response from the server")      

                case _:
                    self.display_error("HTTP error occured:\n{http_error}")

        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error:\n Check your internet connection")

        except requests.exceptions.Timeout:
            self.display_error("Timeout Error:\nThe request timed out")

        except requests.exceptions.TooManyRedirects:
            self.display_error("Too Many Redirects:\nCheck the URL")

        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error:\n{req_error}")

        
        except requests.exceptions.RequestException:
            pass

    def display_error(self,message):
        self.temperature_label.setStyleSheet("font-size: 30px")
        self.temperature_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()

    
    def display_weather(self, data):
        self.temperature_label.setStyleSheet("font-size: 75px;")
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        # temperature_f = (temperature_k * 9/5) - 459.67
        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]


        self.temperature_label.setText(f"{temperature_c:.0f}°C")
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(weather_description)



    @staticmethod
    def get_weather_emoji(weather_id):

        if 200 <= weather_id <= 232:
            return "⛈️⛈️"
        
        elif 300 <= weather_id <= 321:
            return "🌥️🌥️"

        elif 500 <= weather_id <= 531:
            return "🌧️🌧️"

        elif 600 <= weather_id <= 622:
            return "🌨️🌨️"

        elif 701 <= weather_id <741:
            return "🌫️🌫️"

        elif weather_id == 762:
            return "🌋🌋"

        elif weather_id == 771:
            return "💨💨"

        elif weather_id == 781:
            return "🌪️🌪️"

        elif weather_id == 800:
            return "☀️☀️"

        elif 801 <= weather_id <= 804:
            return "☁️☁️"

        else:
            return ""


if __name__ == '__main__':
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())