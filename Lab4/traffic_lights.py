from gpiozero import LED

class TrafficLights:

    def __init__(self):
        self.redLED = LED(11)
        self.yellowLED = LED(13)
        self.greenLED = LED(15)
        self.redLED.off()
        self.yellowLED.off()
        self.greenLED.off()
    
    def red(self):
        self.redLED.on()
        self.yellowLED.off()
        self.greenLED.off()
    
    def yellow(self):
        self.redLED.off()
        self.yellowLED.on()
        self.greenLED.off()
        
    def green(self):
        self.redLED.off()
        self.yellowLED.off()
        self.greenLED.on()