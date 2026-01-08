from sense_hat import SenseHat

sense = SenseHat()

text  = (64, 0, 0)
background = (64, 64, 0)

while True:
    sense.show_message("Esteban Heidrich", text_colour=text, back_colour=background, scroll_speed=0.1)
