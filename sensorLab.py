import time
from machine import Pin, ADC

class sensors:
    def __init__(self, _valueReflection):
        '''
        26	sensor CNY2
        27	sensor CNY1
        '''  
        self.cny2 = ADC(Pin(26)) 
        self.cny1 = ADC(Pin(27)) 
        self.battVoltage = ADC(Pin(28)) 
        self.valueReflection = _valueReflection


    def getCNY2Right(self):
        return self.cny2.read_u16() 
    def getCNY1Left(self):
        return self.cny1.read_u16() 
    def getBattVoltage(self):
        return self.battVoltage.read_u16() 
    def isBorderDetectedByCNYLeft(self):
        return (self.getCNY1Left() < self.valueReflection) 
    def isBorderDetectedByCNYRight(self):
        return (self.getCNY2Right() < self.valueReflection) 