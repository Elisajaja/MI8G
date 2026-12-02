from __future__ import print_function
import RPi.GPIO as IO
import time
from numpy import interp

import sys, math
from grove.adc import ADC

from grove.temperature import *
import seeed_dht

IO.setwarnings(False)
IO.setmode(IO.BCM)

class GroveServo:
    MIN_DEGREE = 0
    MAX_DEGREE = 180
    INIT_DUTY = 2.5

    def __init__(self, channel):
        IO.setup(channel,IO.OUT)
        self.pwm = IO.PWM(channel,50)
        self.pwm.start(GroveServo.INIT_DUTY)

    def __del__(self):
        self.pwm.stop()

    def setAngle(self, angle):
        # Map angle from range 0 ~ 180 to range 25 ~ 125
        angle = max(min(angle, GroveServo.MAX_DEGREE), GroveServo.MIN_DEGREE)
        tmp = interp(angle, [0, 180], [25, 125])
        self.pwm.ChangeDutyCycle(round(tmp/10.0, 1))

Grove= GroveServo




__all__ = ["GroveLightSensor"]

class GroveLightSensor(object):
    '''
    Grove Light Sensor class

    Args:
        pin(int): number of analog pin/channel the sensor connected.
    '''
    def __init__(self, channel):
        self.channel = channel
        self.adc = ADC()

    @property
    def light(self):
        '''
        Get the light strength value, maximum value is 100.0%

        Returns:
            (int): ratio, 0(0.0%) - 1000(100.0%)
        '''
        value = self.adc.read(self.channel)
        return value

Grove = GroveLightSensor


__all__ = ["GroveMoistureSensor"]

class GroveMoistureSensor:
    '''
    Grove Moisture Sensor class

    Args:
        pin(int): number of analog pin/channel the sensor connected.
    '''
    def __init__(self, channel):
        self.channel = channel
        self.adc = ADC()

    @property
    def moisture(self):
        '''
        Get the moisture strength value/voltage

        Returns:
            (int): voltage, in mV
        '''
        value = self.adc.read_voltage(self.channel)
        return value

Grove = GroveMoistureSensor

def main():
    
    #servo moteur
    pin = 12

    servo = GroveServo(pin)
    #capteur de lumière
        
    from grove.helper import SlotHelper
    sh = SlotHelper(SlotHelper.ADC)
    pin = 0
    
    sensor_light = GroveLightSensor(pin)

    print('Detecting light...')
    
    #capteur de moiteur
    from grove.helper import SlotHelper
    sh = SlotHelper(SlotHelper.ADC)
    pin = 2

    sensor_moist = GroveMoistureSensor(pin)

    print('Detecting moisture...')
    
    #capteur de température
    
    pin = 13

    sensor_temp = seeed_dht.DHT("22",  5)
    

    print('Detecting temperature...')


    while True:
            
        #servo moteur 
        for x in range(0, 180):
            #print(x, "degree")
            servo.setAngle(x)
            time.sleep(0.005)
        for x in range(180, 0, -1):
            #print(x, "degree")
            servo.setAngle(x)
            time.sleep(0.005)
            
        #capteur de lumière
 
        print('Light value: {0}'.format(sensor_light.light))
        time.sleep(1)
        
        #capteur de moiteur
        
        m = sensor_moist.moisture
        if 0 <= m and m < 300:
            result = 'Dry'
        elif 300 <= m and m < 600:
            result = 'Moist'
        else:
            result = 'Wet'
        print('Moisture value: {0}, {1}'.format(m, result))
        time.sleep(1)
 
        #capteur de température
        humi, temp = sensor_temp.read()
        print(f"DHT11  Humidity {humi:.1f}%  Temperature {temp:.1f}°C")
        time.sleep(1)



if __name__ == '__main__':
    main()
