import pyrebase
import random
import time
from sense_hat import SenseHat

sense = SenseHat()

# Create new Firebase config and database object
config = {
  "apiKey": "330144809652",
  "authDomain": "sysc3010-lab3-414c0.firebaseapp.com",
  "databaseURL": "https://sysc3010-lab3-414c0-default-rtdb.firebaseio.com/",
  "storageBucket": "sysc3010-lab3-414c0.appspot.com"
}

firebase = pyrebase.initialize_app(config)
db = firebase.database()
username = "Esteban"

def writeData():
    for x in range(10):
        temp = sense.get_temperature()
        humid = sense.get_humidity()
        press = sense.get_pressure()
        
        payload = {
            "temperature": temp,
            "humidity": humid,
            "pressure": press,
            "timestamp": time.time()
        }
        
        try:
            recent_readings = db.child("users").child(username).order_by_key().limit_to_last(2).get()
            for record in recent_readings.each():
            	val = record.val()
                break
            print(f"T: {val.get('temperature', 0):.2f}°C")
            if val.get('temperature', 0) > temp:
                print("current temp is lower than second most recent")
            if val.get('temperature', 0) < temp:
                print("current temp is higher than second most recent")
            if val.get('temperature', 0) == temp:
                print("current temp is the same as the second most recent")
                

            db.child("users").child(username).push(payload)
            print(f"Uploaded data for {username}: T:{temp:.2f} H:{humid:.1f} P:{press:.0f}")
        except Exception as e:
            print(f"Network error: {e}")

        time.sleep(2) 
    


def readData():
    # Returns the entry as an ordered dictionary (parsed from json)
    recent_readings = db.child("users").child(username).order_by_key().limit_to_last(3).get()
    for record in recent_readings.each():
        val = record.val()
        # Pretty printing the data
        print(f"  > T: {val.get('temperature', 0):.1f}°C, "
              f"H: {val.get('humidity', 0):.1f}%, "
              f"P: {val.get('pressure', 0):.0f}hPa")

writeData()
readData()



