"""
Raspberry Pi Pico W/MicroPython exercise:
A simple socket client connect to HC-25

ref:
Raspberry Pi Pico W official book:
Connecting to the Internet with Raspberry Pi Pico W
"""

import time
import network
import socket
import rp2
import ubinascii
from machine import Pin
import json
import struct
import source.vectorLab as vectorLab
import math
import source.motorLab as motorLab
import source.sensorLab as sensorLab

# led = Pin('LED', Pin.OUT)
# # print('Blinking LED Example')

ssid = 'sumoProject'
password = 'bouter20XX'

rp2.country('FR')
wlan = network.WLAN(network.STA_IF)
wlan.active(True)

# See the MAC address in the wireless chip OTP
mac = ubinascii.hexlify(network.WLAN().config('mac'),':').decode()
# print('mac = ' + mac)

wlan.connect(ssid, password)

while not wlan.isconnected():
    print("Waiting to connect:", end='*\r')
    time.sleep(0.5)
    print("Waiting to connect:", end='-\r')
    time.sleep(0.5)
 
# print(wlan.ifconfig())
# print("my IP:", wlan.ifconfig()[0])

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)


s.bind(("0.0.0.0", 5000))

myMotors = motorLab.motors() 
ourID = 2
K = 100
mySensors = sensorLab.sensors(60000)    # threshold 60000

while True:
    time.sleep(0.2)
    try :
        format = "h"*24
        format = "<" + format
        print("waiting for the data", end='-\r')
        data = s.recvfrom(1024)
        data = data[0]
        result = struct.unpack(format, data)

        if result[0] == ourID:
            frontCoord = result[6:8]    # [x,y]
            rearCoord = result[10:12]
            vector = [0,0]
            vector[0] = frontCoord[0] - rearCoord[0]
            vector[1] = frontCoord[1] - rearCoord[1]

            middleCoord = result[8:10]    # [x,y]
            oppMiddleCoord = result[20:22]
            oppVector = [0,0]
            
            oppVector[0] = oppMiddleCoord[0] - middleCoord[0]
            oppVector[1] = oppMiddleCoord[1] - middleCoord[1]

        else:
            frontCoord = result[18:20]    # [x,y]
            rearCoord = result[22:24]
            vector = [0,0]
            vector[0] = frontCoord[0] - rearCoord[0]
            vector[1] = frontCoord[1] - rearCoord[1]

            middleCoord = result[20:22]    # [x,y]
            oppMiddleCoord = result[8:10]
            oppVector = [0,0]
            oppVector[0] = oppMiddleCoord[0] - middleCoord[0]
            oppVector[1] = oppMiddleCoord[1] - middleCoord[1]

        angleRad = vectorLab.angleRad(vector, oppVector)
        angle = angleRad*180/math.pi

        print("Opponent Vector", oppVector)
        print("our robot id : ", result[0], "opponent id : ", result[12])
        print("our robot coords : " , result[6:12] , "opponent coords", result[18:24], vector, "angle: ", angle)
        
        pwmSpeed = int(K*angle)
      
        if mySensors.isBorderDetectedByCNYLeft() == True or mySensors.isBorderDetectedByCNYRight() == True:
            myMotors.motorLeftControl(-80000)    
            myMotors.motorRightControl(-80000)
            time.sleep(0.5)
            myMotors.motorLeftControl(0)
            myMotors.motorRightControl(0)

        else:
            if angle < -20:
                myMotors.motorRotationDirectionControl(pwmSpeed-10000)
           
            elif angle > 20:
                myMotors.motorRotationDirectionControl(pwmSpeed+10000)
           
            else:
                myMotors.motorRotationDirectionControl(0)
                if  mySensors.isBorderDetectedByCNYLeft() == False and mySensors.isBorderDetectedByCNYRight() == False:
                    myMotors.motorLeftControl(50000)   
                    myMotors.motorRightControl(50000)
      
    except:
        print("ERROR: Exception!")