from machine import Pin, PWM
from time import sleep

servo = PWM(Pin(15))   # 信号線をつないだGPの番号
servo.freq(50)         # SG90は50Hzで動かす

try:
    for us in (1500, 1000, 1500, 2000, 1500):  # 中央→片側→中央→反対側→中央
        servo.duty_ns(us * 1000)
        sleep(1)
finally:
    servo.deinit()     # 最後に信号を止める