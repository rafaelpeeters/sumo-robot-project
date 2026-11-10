from machine import Pin 
from time import sleep 
 
led = Pin('LED', Pin.OUT) 
print('Blinking LED Example') 
 
while True: 
  led.value(not led.value()) 
  if led.value() == True: 
    print('on') 
  else: 
    print('off') 
  sleep(0.5)