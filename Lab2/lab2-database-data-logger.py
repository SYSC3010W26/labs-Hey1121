from sense_hat import SenseHat
import sqlite3
import time
from datetime import datetime

sense = SenseHat()
counter = 0;
dbname = 'sensorDB'
while True:
    try:
        connection = sqlite3.connect(dbname)
        cursor = connection.cursor()

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        temperature = sense.get_temperature()
        humidity = sense.get_humidity()
        pressure = sense.get_pressure()
                
        cursor.execute("INSERT INTO sensordata VALUES (?, ?, ?, ?, ?)", (counter, timestamp, temperature, humidity, pressure))
        
        counter += 1
        connection.commit()
        
        print("Data logged")
        time.sleep(1)
    except sqlite3.Error as e:
        print(f"Database error: {e}")
    finally:
        connection.close()