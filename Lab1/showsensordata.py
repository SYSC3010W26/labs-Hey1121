from sense_hat import SenseHat

sense = SenseHat()

text_colour= (64, 0, 0)
background_colour = (64, 64, 64)

pressure = round(sense.get_pressure(), 3)
temperature = round(sense.get_temperature(), 3)
humidity = round(sense.get_humidity(), 3)

text = f"Pressure: {pressure} hPa, Temperature: {temperature} *C Humidity: {humidity} %."

while True:
   sense.show_message(text, text_colour=text_colour, back_colour=background_colour, scroll_speed=0.1)
