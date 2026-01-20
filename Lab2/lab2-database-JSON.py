'''
Script to access weather data from openweathermap.org using a REST API
Data are returned as a JSON string
The JSON string is then deserialized/parsed into a Python dictionary
Sample data fields are printed.

See http://openweathermap.org/current#current for the API

Originally written by Cheryl Schramm ~2015
Updated by James Green Jan-2023
'''

from urllib.request import urlopen 
from urllib.parse import urlencode
import json
from datetime import datetime
import sqlite3

def getWind(city):
    connection = sqlite3.connect('sensorDB')
    cursor = connection.cursor()
    query = 'SELECT WindSpeed FROM Winds WHERE City=? ORDER BY Date DESC LIMIT 1'
    cursor.execute(query, (city,))
    row = cursor.fetchone()
    connection.close()
    return row[0] if row else None

connection = sqlite3.connect('sensorDB')
cursor = connection.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS Winds (City TEXT, Date DATETIME, WindSpeed REAL)')
connection.commit()
connection.close()

# The URL that is formatted: http://api.openweathermap.org/data/2.5/weather?APPID=a808bbf30202728efca23e099a4eecc7&units=imperial&q=ottawa
# As of October 2015, you need an API key.
# Prof Schramm created this API key several years ago. If it doesn’t work, get your own.
apiKey = "a808bbf30202728efca23e099a4eecc7"   
# Query the user for a city
city = input("Enter the name of a city whose weather you want: ")

# Build the URL parameters
params = {"q":city, "units":"metric", "APPID":apiKey }
arguments = urlencode(params)

# Get the weather information
address = "http://api.openweathermap.org/data/2.5/weather"
url = address + "?" + arguments

print(f"Requesting data from URL: {url}")
webData = urlopen(url)
results = webData.read().decode('utf-8')  # results is a JSON string
webData.close()

# Deserialize/parse the JSON string into a Python Dictionary data structure
# See https://www.geeksforgeeks.org/json-loads-in-python/ for loads details
data = json.loads(results)  

currentWind = data['wind']['speed']
currentTime = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

lastWind = getWind(city)

if lastWind is None:
    print(f"First time logging wind for {city}.")
elif currentWind > lastWind:
    print(f"Wind in {city} is higher than last time (was {lastWind}, now {currentWind}).")
elif currentWind < lastWind:
    print(f"Wind in {city} is lower than last time (was {lastWind}, now {currentWind}).")
else:
    print(f"Wind in {city} is the same as last time ({currentWind}).")
    
connection = sqlite3.connect('sensorDB')
cursor = connection.cursor()
cursor.execute("INSERT INTO Winds (City, Date, WindSpeed) VALUES (?, ?, ?)", (city, currentTime, currentWind))
connection.commit()
connection.close()

