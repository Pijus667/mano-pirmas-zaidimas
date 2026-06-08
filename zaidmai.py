import random

choices = ["akmuo", "popierius", "žirklės"]

while True:
    user = input("akmuo / popierius / žirklės: ")
    comp = random.choice(choices)

    print("Kompiuteris:", comp)

    if user == comp:
        print("Lygiosios")
    elif (user == "akmuo" and comp == "žirklės") or \
         (user == "popierius" and comp == "akmuo") or \
         (user == "žirklės" and comp == "popierius"):
        print("Laimejai!")
    else:
        print("Pralaimejai")
        
