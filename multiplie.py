import numpy as np
import time, sys
from datetime import datetime
import os
os.system('clear')



NN=12                           # Max de la table, 10 ou 12
TT=30                           # Temps max par opération
print()
print()
print("Bonjour, bienvenue au jeu MULTIPLIE.")
print()

nom=input('Quel est ton nom ? ')
date=datetime.today().strftime('%Y%m%d%H%M')
scorefile=date+'_'+nom.replace(" ","")+".score"
message="| Table | Note | % | Temps moyen |"
print(message,file=open(scorefile,"w"))

continuer=1
while continuer==1:
    x=input('Tu veux pratiquer quelle table ? ')
    x=int(x)
    print()
    input("D'accord. Appuie sur ENTER pour commencer.")
    os.system('clear')
    print()
    os.system('clear')
    print("C'est parti mon kiki !")
    print()


    bons=0
    mauvais=0

    ys=[]
    cherche=1
    while cherche==1:
        y1=np.random.randint(1,NN+1)
        if y1 not in ys:
            ys.append(y1)
        if len(ys) == NN:
            cherche=0


    t0=time.perf_counter()          # Démarrer chrono
    ii=0
    for y in ys:
        ii+=1

        try:
            z=input(str(x)+' x '+str(y)+' = ') 

            if int(z) is int(x*y):
                print("Bravo !")
                print()
                bons=bons+1

            else:
                print("Erreur, la réponse est "+str(x*y))
                print()
                mauvais=mauvais+1

        except:
            mauvais=mauvais+1
            print("Tu dois entrer un nombre. La réponse est "+str(x*y))
            print()

    t1=time.perf_counter()          # Arrêt chrono
    ttotal=t1-t0                    # Calcul du temps 


    note=int(100*bons/(bons+mauvais))
    tempsmoy=round(ttotal/NN,1)
    print("--------------------------------------------------")
    print("Table de "+str(x))

    print("Ta note est "+str(bons)+"/"+str(bons+mauvais)+" = "+str(note)+"%")
    print("Tu as passé en moyenne "+str(tempsmoy)+" secondes par exercice.")
    if note >= 60:
        print("Bravo, tu passes !")
    else:
        print("Échec et math. Désolé.")
    print()

    message="| Table de "+str(x)+" | "+str(bons)+"/"+str(bons+mauvais)+" | "+str("{:3.0f}".format(note))+"% | Moyenne de "+str(tempsmoy)+" secondes |"
    print(message,file=open(scorefile,"a"))


