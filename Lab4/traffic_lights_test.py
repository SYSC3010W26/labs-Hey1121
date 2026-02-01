from traffic_lights import TrafficLights

lights = TrafficLights()

print("Testing red")
lights.red()
assert lights.redLED.value == 1
assert lights.yellowLED.value == 0
assert lights.greenLED.value == 0

print("Testing yellow")
lights.yellow()
assert lights.redLED.value == 0
assert lights.yellowLED.value == 1
assert lights.greenLED.value == 0

print("Testing green")
lights.green()
assert lights.redLED.value == 0
assert lights.yellowLED.value == 0
assert lights.greenLED.value == 1 

print("All pass")

