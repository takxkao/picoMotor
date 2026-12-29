from machine import Pin
from time import sleep

led = Pin("LED", Pin.OUT)   # Pico本体のLED

for i in range(5):          # 5回点滅する
    led.on()
    sleep(0.5)
    led.off()
    sleep(0.5)