import datetime
import time

invalid = True

while (invalid):
    # Avoir une heure valide 
    print("Veuillez entrer une heure valide (format HH:MM) : ")
    user_input = input(">> ")
    # Convertir l'heure en entier
    alarmTime = [int(n) for n in user_input.split(":")]
    # Vérifier si l'heure est valide
    if alarmTime[0] >= 24 or alarmTime[0] < 0:
        invalid = True
    elif alarmTime[1] >= 60 or alarmTime[1] < 0:
        invalid = True
    else:
        invalid = False

# Nombre de secondes dans une heure, une minute et une seconde 
seconds_hms = [3600, 60, 1]
# Convertir l'alarme en secondes
alarmSeconds = sum(a*b for a, b in zip(seconds_hms[:len(alarmTime)], alarmTime))
# Maintenant 
now = datetime.datetime.now()
#Maintenant en seconde 
CurrentTimeInSeconds = sum([a*b for a, b in zip(seconds_hms, [now.hour, now.minute, now.second])])
secondsuntilalarm = alarmSeconds - CurrentTimeInSeconds

if secondsuntilalarm < 0:
    secondsuntilalarm += 86400 # Nombre de secondes dans une journée

    print("L'alarme est réglée pour demain à {} heures et {} minutes.".format(alarmTime[0], alarmTime[1]))
    print("L'alarme sonnera à %s" % datetime.timedelta(seconds=secondsuntilalarm))

for i in range (0, secondsuntilalarm):
    time.sleep(1)
    secondsuntilalarm -= 1
    print("Il reste %s" % datetime.timedelta(seconds=secondsuntilalarm))

time.sleep(secondsuntilalarm)
print ("ALARM! ALARM! ALARM!")