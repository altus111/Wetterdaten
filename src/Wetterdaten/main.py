
import sys
import os
import requests
import json
import urllib.parse
from time import sleep
from datetime import datetime
import inspect
from enum import Enum
#from Wetterdaten.user_input.input_handler import userInput
from logger.wetterlogger import Logger
from user_input import userInput

def load_config():
    # Absoluten Pfad zur Datei config.json ermitteln
    # config-datei öffnen und laden
    script_dir = os.path.dirname(os.path.abspath(__file__))  # Pfad zum aktuellen Skript
    config_path = os.path.join(script_dir, '..', 'config.json')  # Eine Ebene höher weil config.json dort liegt
    if os.path.exists(config_path) == True:
        try:
            with open(config_path, 'r') as f: #mit with wird die Datei automatisch geschlossen
                config = json.load(f)
            print("Konfiguration erfolgreich geladen.")
        except FileNotFoundError:
            print(f"Datei nicht gefunden: {config_path}")
        except json.JSONDecodeError:
            print("Fehler beim Parsen der config.json")
    else: #nur zu Testzwecken
        print(f"Datei nicht gefunden: {config_path}")
        config = {
            "WeatherPro": {
                "Endpoint_URL": "https://api.openweathermap.org/data/2.5/weather",
                "ApiKey": "9acc5ac99ab484b08d9c8f9e3b6dcccb"
            }
        }
    return config
def user_input():
    
    userInputs = userInput() #Instanz der Klasse userInput
    print("Bitte geben Sie die folgenden Parameter ein:")
    print("Drücken Sie Enter für die Vorgabewerte in eckigen Klammern")
  

    default_Filename = "wetter.log"
    filename = input(f"Logfile Name [*{default_Filename}]:")
    if filename == "":
        filename = default_Filename
    userInputs.file_name = filename
    default_Path = "./"
    path = input(f"Logfile Pfad [*{default_Path}]:")
    if path == "":
        path = default_Path
    userInputs.file_path = path

    default_mode = "a"
    mode = input("Datenlogger neu oder anhaengen [n,*a]?")
    if mode == "":
        mode = default_mode
    elif mode == 'n':
        mode = 'w' 
    userInputs.mode = mode

    default_polling= 5
    polling_time = input(f"Polling-Time {default_polling} sek:")
    if polling_time == "":
        polling_time = default_polling
    userInputs.polling_time = polling_time

    ort_default = 'Balgach'
    ort = input(f"Ort  [*{ort_default}]   :")
    if ort == "":
        ort = ort_default
    ort_encoded = urllib.parse.quote(ort)
    userInputs.ort = ort_encoded

    language_default = 'de'
    language = input(f"Sprache [*{language_default},el,en,fr,hr,it]:")
    if language == '':
        language = language_default
    userInputs.language = language

    units_default = "metric"
    units = input(f"Units [*{units_default},standard, imperial]:")
    if units == '':
        units = units_default
        units_letter='°C'
    if units == 'imperial':
        units_letter='°F'
    elif units == 'standard':
        units_letter='K'
    userInputs.units = units

    delimiter_default = ";"
    delimiter = input(f"Trennzeichen [*{delimiter_default},'_','-']:")
    if delimiter == '':
        delimiter = delimiter_default
    userInputs.delimiter = delimiter

    max_entries_default = 1000
    max_entries = input(f"Maximale Anzahl Einträge [*{max_entries_default}]:")
    if max_entries == '':
        max_entries = max_entries_default
    userInputs.max_entries = max_entries

    return userInputs
def fetch_weather_data(ort, units, language, appId, end_point_url):
    request_url = f'{end_point_url}?q={ort}&units={units}&lang={language}&appid={appId}'
    response = requests.get(request_url)
    response.text
    return response.text

def createLogLine(separator, jsonResponse):
    #separator = ";"
    zeit = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ort = jsonResponse["name"]
    land = jsonResponse["sys"]["country"]
    temperatur=f'{jsonResponse["main"]["temp"]}'
    feuchtigkeit = f'{jsonResponse["main"]["humidity"]}'
    wetterbeschreibung = jsonResponse["weather"][0]["description"]
    log_line = [zeit, land,ort, temperatur, feuchtigkeit, wetterbeschreibung]
    log_line = separator.join(log_line)
    return log_line
def check_response(responseStr):
    print("Du bist in Funktion:", inspect.currentframe().f_code.co_name)
    jsonResponse = json.loads(responseStr)
    print(f'responsestr: {jsonResponse}')
    code = jsonResponse["cod"]
    meldung = "ok"
    if "message" in jsonResponse:
        print("Meldung:", jsonResponse["message"])
        meldung = jsonResponse["message"]
    else:
        print("Key 'message' ist nicht vorhanden.")
    
    #        
    #print(f'Code:{jsonResponse["cod"]} Meldung: {jsonResponse["message"]}')
    return code, meldung
if __name__ == '__main__':
    cfg = load_config() #config laden
    end_point_url = cfg["WeatherPro"]["Endpoint_URL"]  #Endpunkt-URL aus der config 
    appId = cfg["WeatherPro"]["ApiKey"] #API-Key aus der config
    userInputs = user_input() #Instanz der Klasse userInput
    print(userInputs)
    log = Logger(userInputs.file_path, userInputs.file_name, append=(userInputs.mode), delimiter=";", max_entries=userInputs.max_entries, strategy="FixedSlices")
    orte = ['Balgach', 'Gams', 'Feldkirch', 'New York', 'London', 'Tokio']
    max_requests = 2
    counter = 0
    doloop = True
    while doloop:
        for ort in orte:
            wetterdata = fetch_weather_data(orte[0], userInputs.units, userInputs.language, appId, end_point_url) #erster request um zu testen ob alles ok ist   
            code, meldung = check_response(wetterdata)
            if code == 200:
                    jsonResponse = json.loads(wetterdata)
                    print("Erfolgreiche Anfrage")
                    tmpTemp = jsonResponse["main"]["temp"]
                    tmpTemp = round(tmpTemp, 1)
                    jsonResponse["main"]["temp"] = tmpTemp

                    print(f'Aktuelle Temperatur in {jsonResponse["name"]}: {jsonResponse["main"]["temp"]}')
                    line = createLogLine(";", jsonResponse)
                    log.logging("Info",line)
            else:
                    log.logging("Error",f'Fehler bei der Anfrage. Code: {code}, Meldung: {meldung}')
                    print(f'Fehler bei der Anfrage. Code: {code}, Meldung: {meldung}')        

        counter += 1
        print(f'Anzahl Requests: {counter}')
        if counter >= max_requests:
            doloop = False
            print("Fertig")   
        sleep(int(userInputs.polling_time))
