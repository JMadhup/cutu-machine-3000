from machine import PWM, Pin
import utime

b = 20

buzzer = PWM(Pin(b))
buzzer.duty_u16(0)

def tone(freq, ms):
    if freq == 0:
        buzzer.duty_u16(0)
    else:
        buzzer.freq(freq)
        buzzer.duty_u16(32768)
    utime.sleep_ms(ms)
    buzzer.duty_u16(0)
    
def beep_yes(): tone(880, 80);  utime.sleep_ms(10); tone(1046, 120)

def beep_no():  tone(300, 200)

def beep_win():
    for f, d in [(523,100),(659,100),(784,100),(1047,320)]:
        tone(f, d); utime.sleep_ms(20)
while True:
    beep_win()