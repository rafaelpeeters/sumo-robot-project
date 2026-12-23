import source.motorLab as motorLab
import time

myMotors = motorLab.motors() 

speed = 60000
while True:
    print("Speed", speed)
    myMotors.motorLeftControl(speed)    # min: 10000, max: 100000 ?
    myMotors.motorRightControl(speed)
    speed = speed+500
    time.sleep(0.5)