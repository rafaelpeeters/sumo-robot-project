import sensorLab
import time

print("test senseurs") 
mySensors = sensorLab.sensors(60000) 

while True:
    print(mySensors.getCNY2Right())
    print(mySensors.getCNY1Left())
    # print(mySensors.getBattVoltage())
    print(mySensors.isBorderDetectedByCNYLeft())
    print(mySensors.isBorderDetectedByCNYRight())
    time.sleep(1)
