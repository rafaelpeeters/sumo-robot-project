import time
from machine import Pin, PWM

class motors:
    def __init__(self):
        '''
        18	Direction Moteur Left
        19	Vitesse Moteur Left
        20	Direction Moteur Right
        21	Vitesse Moteur Right
        '''  
        print("init moteur")
        self.DirMotLeft = Pin(Pin(18), Pin.OUT)
        self.VitMotLeft = PWM(Pin(19))
        self.DirMotRight = Pin(Pin(20), Pin.OUT)
        self.VitMotRight = PWM(Pin(21))
        # Set the PWM frequency.
        self.VitMotLeft.freq(500)
        self.VitMotRight.freq(500)

    def motorLeftControl(self,pwmSpeed):

        if pwmSpeed <  0: 
            self.DirMotLeft.value(1)
            pwmSpeed = -pwmSpeed
        else:
            self.DirMotLeft.value(0)  
        self.VitMotLeft.duty_u16(pwmSpeed)

    def motorRightControl(self, pwmSpeed):
        if pwmSpeed <  0: 
            self.DirMotRight.value(1)
            pwmSpeed = -pwmSpeed
        else:
            self.DirMotRight.value(0)  
        self.VitMotRight.duty_u16(pwmSpeed)
    
    def motorClockWiseControl(self, pwmSpeed):
        pwmSpeed = abs(pwmSpeed)
        self.motorLeftControl(-pwmSpeed)
        self.motorRightControl(pwmSpeed) 

    def motorCounterClockWiseControl(self, pwmSpeed):
        pwmSpeed = abs(pwmSpeed)
        self.motorLeftControl(pwmSpeed)
        self.motorRightControl(-pwmSpeed)

    def motorRotationDirectionControl(self, pwmSpeed):
        # pwmSpeed positive -> counter clockwise
        # pwmSpeed negative -> clockwise
        self.motorLeftControl(pwmSpeed)
        self.motorRightControl(-pwmSpeed)
                      
    def motorRotationMoveForwardControl(self, rotPwmSpeed,moveAverageSpeed):
        # pwmSpeed positive -> counter clockwise
        # pwmSpeed negative -> clockwise
        self.motorLeftControl(rotPwmSpeed + moveAverageSpeed)
        self.motorRightControl(-rotPwmSpeed + moveAverageSpeed)
    def motorStop(self):
        self.motorRotationMoveForwardControl(0,0)