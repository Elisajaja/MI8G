#Importations pour le fonctionnement physique du Raspberry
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

#Importations et lien avec la base de donnéess
import os
from pymongo import MongoClient


# 1. Connexion à la base de données

from pymongo import MongoClient


uri = "il faut mettre le vrai mot de passe à la place mais os.eniron ne marche pas avec geany"

client = MongoClient(uri)
print(client)

try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)
'''

# 2. Sélection de la collection (équivalent d'une table en SQL)
collection = db["utilisateurs"]

# 3. Envoyer UN seul document (un dictionnaire Python)
nouvel_utilisateur = {
    "nom": "Alice",
    "age": 28,
    "ville": "Paris"
}
resultat = collection.insert_one(nouvel_utilisateur)
print("ID inséré :", resultat.inserted_id)

# 4. Envoyer PLUSIEURS documents d'un coup (une liste de dictionnaires)
plusieurs_utilisateurs = [
    {"nom": "Bob", "age": 34, "ville": "Lyon"},
    {"nom": "Charlie", "age": 22, "ville": "Marseille"}
]
resultats = collection.insert_many(plusieurs_utilisateurs)
print("IDs insérés :", resultats.inserted_ids)

'''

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
    
    # déclaration de chaque capteur avec leur pin respectifs
    
    #servo moteur
    pin = 12

    servo = GroveServo(pin)
    #capteur de lumière
        
    from grove.helper import SlotHelper
    sh = SlotHelper(SlotHelper.ADC)
    pin = 0
    
    sensor_light = GroveLightSensor(pin)


    
    #capteur de moiteur
    from grove.helper import SlotHelper
    sh = SlotHelper(SlotHelper.ADC)
    pin = 2

    sensor_moist = GroveMoistureSensor(pin)

    #capteur de température
    
    pin = 13

    sensor_temp = seeed_dht.DHT("22",  5)
    


    while True: #boucle principale
 
        #capteur de lumière
        
        lumiere = format(sensor_light.light)
 
        print('Light value: ', lumiere)
        time.sleep(1)
        
        
        #capteur de température (capteur humidité ne fonctionne pas)
        humi, temp = sensor_temp.read()
        print(f"DHT11  Temperature {temp:.1f}°C")
        time.sleep(1)
        
        
        #capteur de moiteur
        
        m = 100
        if 0 <= m and m < 300: #La terre est sèche
            result = 'Sec'
        elif 300 <= m and m < 700: #La terre est humide
            result = 'Bon'
        else:
            result = 'Saturé'
        print('Moisture value: {0}, {1}'.format(m, result)) #La terre est trop humide
        time.sleep(1)
 
                   
        #servo moteur 
        if result == "Sec" : #Condition de déclenchement de l'arrosage (arbitraire pour l'instant)
            for x in range(0, 180): #Ouvre le bouchon, l'eau coule
                print(x, "degree")
                servo.setAngle(x)
                time.sleep(0.005)
            time.sleep(5) #l'eau coule
            for x in range(180, 0, -1): #referme le bouchon, l'eau arrête de couler
                print(x, "degree")
                servo.setAngle(x)
                time.sleep(0.005)
            



if __name__ == '__main__':
    main()
