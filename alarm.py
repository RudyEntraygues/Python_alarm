from tkinter import *
import datetime
import time
import winsound

invalid = True
finish = False

while (finish == False):

    windows=Tk()
    windows.title("Alarm Clock")
    htLabel = Label(windows, text="Entrez l'heure de l'alarme (format HH:MM) : ")
    htLabel.pack()
    ht = StringVar()
    ht.set("00:00")
    saisieHT = Entry(windows, textvariable=ht)
    saisieHT.pack()
    bouton1 = Button(windows, text="Valider", command=windows.quit)
    bouton1.pack()

    while (invalid):
        # Avoir une heure valide 
        print("Veuillez entrer une heure valide (format HH:MM) : ")
        user_input = input(">> ")
        # Convertir l'heure en entier
        try:
            heure, minute = user_input.split(":")
            alarmTime = [int(heure), int(minute)]
        except ValueError:
            print("Format d'heure invalide. Veuillez entrer une heure au format HH:MM.")
            continue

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
        print("L'alarme sonnera dans %s" % datetime.timedelta(seconds=secondsuntilalarm))

    for i in range (0, secondsuntilalarm):
        time.sleep(1)
        secondsuntilalarm -= 1
        print("Il reste %s" % datetime.timedelta(seconds=secondsuntilalarm))

    time.sleep(secondsuntilalarm)
    print ("ALARM! ALARM! ALARM!")
    for i in range(5):
        winsound.Beep(1000, 500) # Fréquence de 1000 Hz pendant 1 seconde
        time.sleep(0.2)
    print("Voulez vous mettre une autre alarme ? (oui/non): ")
    user_inputyorn = input(">> ").strip().lower()
    if user_inputyorn == "oui":
        finish = False
        invalid = True
    elif user_inputyorn == "non":
        finish = True
    else: 
        print("c'est oui ou non enfaite...")
        time.sleep(3)
        print("Au revoir !")
        invalid = False
        finish = True