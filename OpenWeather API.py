from pyowm.owm import OWM
from pyowm.utils.config import get_default_config

config_dict = get_default_config()
config_dict['language'] = 'az'
owm = OWM('4e32917a4c00ee38f69c9128e0a86532', config_dict)

place = input("Hansi bolgedensena?: ")

mgr = owm.weather_manager()
observation = mgr.weather_at_place(place)
w = observation.weather

status = w.detailed_status
wind = observation.weather.wind()
temp = w.temperature('celsius')['temp']

print( place + " seherinde " + status)
print( "temperatur: " + str(temp))
print( "kuleyin sureti: " + str(wind))

if temp < 0:
    print("hava buzdu ala")
elif temp < 10:
    print(" bunada sukur")
elif temp < 20:
    print(" hava babatdiya" )
else:
    print("yaprak kipirdamiyor")

input()
