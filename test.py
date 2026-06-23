from machine import Pin
import time
from picozero import pico_led

led = Pin("LED", Pin.OUT)

while True:
    led(1)
    time.sleep(0.5)
    led(0)
    time.sleep(0.5)