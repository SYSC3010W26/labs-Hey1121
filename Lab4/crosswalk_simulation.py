from traffic_lights import TrafficLights
import time
from gpiozero import Button


lights = TrafficLights()
crosswalk = Button(7)

while True:
    lights.red()
    time.sleep(5)
    lights.green()
    crosswalk.wait_for_press(5)
    lights.yellow()
    time.sleep(2)

