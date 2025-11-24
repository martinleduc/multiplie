from inputimeout import inputimeout, TimeoutOccurred
import numpy as np
import time, sys
import os
os.system('clear')

NN=12                           # Max de la table, 10 ou 12
TT=30                           # Temps max par opération
print()
print()
print("Bonjour, bienvenue au jeu MULTIPLO.")
print()



x=int(inputimeout(prompt='Tu veux pratiquer quelle table ? ') )
print()
#print("D'accord. Tu auras un temps maximal de "+str(TT)+" secondes par exercice." )
input("D'accord. Appuie sur ENTER pour commencer.")
os.system('clear')
print()
input("Je n\'ai rien entendu, APPUIE PLUS FORT !!!!")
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
        #z=inputimeout(prompt="Numéro "+str(ii)+":\n "+str(x)+' x '+str(y)+' = ', timeout=TT)
        z=inputimeout(prompt=str(x)+' x '+str(y)+' = ', timeout=TT) 

        if int(z) is int(x*y):
            print("Bravo !")
            print()
            bons=bons+1

        else:
            print("Erreur, la réponse est "+str(x*y))
            print()
            mauvais=mauvais+1


    except TimeoutOccurred:
        mauvais=mauvais+1        
        print("Pas assez vite ! La réponse est "+str(x*y))
        print()
    except:
        mauvais=mauvais+1
        print("Tu dois entrer un nombre. La réponse est "+str(x*y))
        print()
        
t1=time.perf_counter()          # Arrêt chrono
ttotal=t1-t0                    # Calcul du temps 

print("--------------------------------------------------")
print()

note=int(100*bons/(bons+mauvais))
print("Ta note est "+str(bons)+"/"+str(bons+mauvais)+" = "+str(note)+"%")
print("Tu as passé en moyenne "+str(round(ttotal/NN,1))+" secondes par exercice.")
if note >= 60:
    print("Bravo, tu passes !")
else:
    print("Échec et math. Désolé.")
print()


