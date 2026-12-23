import source.motorLab as motorLab
import time
# Construct PWM object, with LED on Pin(25). 
print("test moteur") 
myMotors = motorLab.motors() 
#while(1): 
#    myMotors.motorLeftControl(10000)    # min: 10000, max: 100000 ?
#    myMotors.motorRightControl(10000) 
angle = 90
K = 0.01
myMotors.motorRotationDirectionControl(100000)
time.sleep(K*angle)
myMotors.motorRotationDirectionControl(0)