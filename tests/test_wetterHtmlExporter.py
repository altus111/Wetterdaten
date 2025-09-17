#!/usr/bin/python3
import http.server
import socketserver
import threading
import os
import json
import requests
import time
from datetime import datetime

class WeatherHtmlExporter:
    def __init__(self,output_path: str = "./weather_report.html",ort: str = "Balgach"):
        self.api_key =self.get_apikey()
        self.output_path = output_path
        self.endpoint = "https://api.openweathermap.org/data/2.5/weather"
    def __str__(self):
        return f"""
            API Key      : {self.api_key}
            Output Path  : {self.output_path}
            Endpoint     : {self.endpoint}
        """
    
    def get_apikey(self):
        """Liest den API-Key aus der config.json eine Ebene über dem Skriptverzeichnis."""
        script_dir = os.path.dirname(os.path.abspath(__file__))
        config_path = os.path.join(script_dir, '..', 'config.json')

        if not os.path.exists(config_path):
            raise FileNotFoundError(f"Datei nicht gefunden: {config_path}")

        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            print("Konfiguration erfolgreich geladen.")
            return config["WeatherPro"]["ApiKey"]
        except json.JSONDecodeError as e:
            raise ValueError(f"Fehler beim Parsen der config.json: {e}")
        except KeyError:
            raise KeyError("Der Eintrag 'WeatherPro.ApiKey' fehlt in der config.json")
    def fetch_weather(self, city: str, lang: str = "de", units: str = "metric") -> dict:
        """Holt Wetterdaten von OpenWeather für eine Stadt."""
        url = f"{self.endpoint}?q={city}&appid={self.api_key}&lang={lang}&units={units}"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    def create_html(self, weather_data: dict) -> str:
        """Erstellt HTML-Code aus den Wetterdaten."""
        city = weather_data["name"]
        country = weather_data["sys"]["country"]
        temp = round(weather_data["main"]["temp"], 1)
        humidity = weather_data["main"]["humidity"]
        description = weather_data["weather"][0]["description"]
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        html = f"""<!DOCTYPE html>
            <html lang="de">
            <head>
                <meta charset="UTF-8">
                <title>Wetterbericht für {city}</title>
                <style>
                    body {{ font-family: Arial, sans-serif; margin: 2rem; }}
                    .card {{ border: 1px solid #ccc; padding: 1rem; border-radius: 10px; width: 300px; }}
                    h1 {{ font-size: 1.4rem; }}
                    .temp {{ font-size: 2rem; }}
                </style>
            </head>
            <body>
                <div class="card">
                    <h1>Wetter in {city}, {country}</h1>
                    <p><strong>Stand:</strong> {time_now}</p>
                    <p class="temp">{temp} °C</p>
                    <p><strong>Feuchtigkeit:</strong> {humidity} %</p>
                    <p><strong>Beschreibung:</strong> {description}</p>
                </div>
            </body>
            </html>"""
        return html

    def export_to_file(self, html_content: str):
        """Speichert den HTML-Code in einer Datei."""
        with open(self.output_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"HTML-Datei erstellt: {os.path.abspath(self.output_path)}")

    def run(self, city: str):
        """Hauptfunktion: Wetter holen, HTML bauen, Datei speichern."""
        data = self.fetch_weather(city)
        html = self.create_html(data)
        self.export_to_file(html)
        #self.start_webserver()
    def start_webserver(self,port=8000):
        handler = http.server.SimpleHTTPRequestHandler
        httpd = socketserver.TCPServer(("", port), handler)

        def run_server():
            print(f"Server läuft auf http://192.168.0.35:{port}")
            print("Zum Beenden STRG+C drücken")
            httpd.serve_forever()

        # Server im Hintergrund-Thread starten
        thread = threading.Thread(target=run_server, daemon=True)
        thread.start()
if __name__ == "__main__":

    ort = input("Geben Sie den Ort ein (z.B. Balgach): ")
    exporter = WeatherHtmlExporter()
    exporter.run("Balgach")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Beendet durch Benutzer.")
