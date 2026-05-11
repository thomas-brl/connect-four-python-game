import tkinter as tk
import numpy as np
import time
from random import *

racine=tk.Tk()
racine.title("Puissance 4")
#permet de mettre en plein ecran
racine.attributes("-fullscreen",True)
#longueur de notre ecran
longueur=racine.winfo_screenwidth()
#largeur de notre ecran
hauteur=racine.winfo_screenheight()

"""Fonctions"""

#fontion qui cree le texte et les boutons du menu accueil
def start():
    text_p4=tk.Label(racine,text="Puissance 4",font=("Arial",int(longueur*0.04),'bold'),fg="#e61919")
    text_p4.pack(padx=(int(longueur*0.05)),pady=(int(hauteur*0.09)))
    bouton_jouer=tk.Button(racine,text="Jouer",font=("Arial",int(longueur*0.015)),padx=30,bg="#3dcc27",activebackground='#34b521',command=initialisation)
    bouton_jouer.pack(pady=10)
    bouton_charger=tk.Button(racine,text="Charger",font=("Arial",int(longueur*0.015)),padx=10,bg="#f0d829",activebackground='#d6c124',command=charger)
    bouton_charger.pack(pady=10)
    bouton_quitter=tk.Button(racine,text="Quitter",font=("Arial",int(longueur*0.015)),padx=21,bg="#ff2b2b",activebackground='#e61919',command=lambda:fermer_fenetre(racine))
    bouton_quitter.pack(pady=10)

#fonction qui initialise notre puissance 4
def initialisation():
    global canvas, canvas2, grille, joueur, total_grille, victoire, gagnant, historique, coordonnees
    #supprime tout les elements de notre fenetre
    for elements in racine.winfo_children():
        elements.destroy()
    #creation du nombre total de jetons de la grille
    total_grille=0
    #creation de la valeur victoire
    victoire=False
    #joueur choisi au hasard
    joueur=randint(1,2)
    #liste vide pour enregistre le coup fait
    historique=[]
    #liste qui va enregistrer les coordonnees de chaque coup
    coordonnees=[]
    #variable gagnant
    gagnant=None
    #creation d'un canvas pour les textes
    canvas=tk.Canvas(racine,width=longueur,height=hauteur)
    #creation d'un canvas pour la grille
    canvas2=tk.Canvas(racine,width=longueur,height=hauteur)
    #creation de la grille de jeu
    affichage()
    #creation de la grille vide
    grille=np.zeros((6,7),dtype=int)
    #s'active quand on fait clic gauche
    canvas2.bind("<Button-1>",clic)

#fonction qui charge une partie precedemment sauvegarde
def charger():
    global canvas,canvas2,grille,joueur,total_grille,victoire,gagnant,historique,coordonnees
    #supprime tout les elements de notre fenetre
    for element in racine.winfo_children():
        fermer_fenetre(element)
    #recuperation de la grille sauvegardee
    grille=np.load("partie.npy")
    #recuperation du joueur de la partie sauvegardee
    joueur=np.load("joueur.npy")
    #creation du nombre total de jetons de la grille
    total_grille=0
    #liste vide pour enregistre le coup fait
    historique=[]
    #liste qui va enregistrer les coordonnees de chaque coup
    coordonnees=[]
    #variable gagnant
    gagnant=None
    #creation d'un canvas pour les textes
    canvas=tk.Canvas(racine,width=longueur,height=hauteur)
    #creation d'un canvas pour la grille
    canvas2=tk.Canvas(racine,width=longueur,height=hauteur)
    #creation de la grille de jeu
    affichage()
    #dessine la grille chargee
    dessiner()
    #s'active quand on fait clic gauche
    canvas2.bind("<Button-1>",clic)

#fonction qui sauvegarde une partie en cours
def sauvegarder():
    np.save("partie",grille)
    np.save("joueur",joueur)

#fonction qui ferme la fenetre tkinter
def fermer_fenetre(x):
    x.destroy()

#fonction qui affiche la grille dans notre fenetre tkinter
def affichage():
    global longueur,hauteur,text_fin1,text_fin2,text_joueur,bouton_annuler,bouton_sauvegarder
    #textes du jeu
    text_joueur=tk.Label(canvas,text="Le joueur "+nom_joueur(joueur)+" commence.",fg=couleur_joueur(joueur),font=("Arial",int(longueur*0.02)))
    text_joueur.grid(column=1,row=0,pady=20)
    text_fin1=tk.Label(canvas,text="")
    text_fin1.grid_forget()
    text_fin2=tk.Label(canvas,text="")
    text_fin2.grid_forget()
    #boutons du jeu
    bouton_sauvegarder=tk.Button(canvas,text="Sauvegarder",font=("Arial",int(longueur*0.01)),bg="#3dcc27",activebackground='#34b521',command=sauvegarder)
    bouton_sauvegarder.grid(column=0,row=3)
    bouton_annuler=tk.Button(canvas,text="Annuler coup",font=("Arial",int(longueur*0.01)),bg="#f0d829",activebackground='#d6c124', command=annuler)
    bouton_annuler.grid_forget()
    bouton_menu=tk.Button(canvas,text="Menu",font=("Arial",int(longueur*0.01)),bg="#ff9900",activebackground='#bf7300',command=retour_menu)
    bouton_menu.grid(column=2,row=3)
    canvas.pack()

    #coordonnees pour la grille
    x,y=longueur//2,0
    #cree un grand rectangle bleu qui est la grille
    canvas2.create_rectangle(x-350,y,x+350,y+600,width=0,fill="blue")
    #cree l'effet de lumiere sur la grille
    canvas2.create_line(x-350,y,x+350,y,width=3,fill="#b1b1fa")
    canvas2.create_line(x-350,y,x-350,y+600,width=3,fill="#b1b1fa")
    canvas2.create_line(x-350,y+600,x+350,y+600,width=3,fill="#000000")
    canvas2.create_line(x+350,y,x+350,y+600,width=3,fill="#000000")
    #on met un ecart pour rendre la grille plus belle
    ecart=15
    #coordonnees pour les cercles
    x1,x2=(x-350)+ecart,(x-250)-ecart
    y1,y2=ecart,(100)-ecart
    for i in range(6):
        for j in range(7):
            #cree des petits cercles blancs qui font les trous de la grille
            canvas2.create_oval(x1,y1,x2,y2,fill="white")
            x1+=100
            x2+=100
        x1,x2=(x-350)+ecart,(x-250)-ecart
        y1+=100
        y2+=100
    y1,y2=ecart,(100)-ecart
    canvas2.pack()

#fonction qui annule la pose de jeton
def annuler():
    global historique,coordonnees,joueur,text_joueur,text_fin1,text_fin2,victoire
    if historique!=[]:
        derniere_ligne=coordonnees[-1][0]
        derniere_colonne=coordonnees[-1][1]
        #on annule le coup dans la grille
        grille[derniere_ligne][derniere_colonne]=0
        #on annule le coup sur le dessin
        canvas2.delete(historique[-1])
        #on enleve les coordonnees du dernier jeton 
        coordonnees.pop()
        #on enleve le dernier jeton cree
        historique.pop()
        #on verifie si il y a victoire
        verification(joueur)
        #on change le joueur
        if joueur==1:
            joueur=2
        elif joueur==2:
            joueur=1
        #on actualise les textes si il n'y a pas victoire 
        if victoire==False:
            text_joueur.config(text="C'est au tour du joueur : "+nom_joueur(joueur),fg=couleur_joueur(joueur),font=("Arial", 40))
            text_joueur.grid(column=1,row=0,pady=20)
            bouton_sauvegarder.grid(column=0,row=3)
            text_fin1.grid_forget()
            text_fin2.grid_forget()
    #on enleve le bouton si aucun jeton n'a été placé
    if coordonnees==[]:
        bouton_annuler.grid_forget()

#fonction qui s'active des qu'on clique sur la grille
def clic(event):
    global longueur,hauteur,victoire,joueur,total_grille,historique,coordonnees
    #condition qui permet d'arreter les clics si la partie est finie
    if victoire==False:
        #on prend les coordonnees du clic
        x=event.x
        ecart=15
        #condition qui verifie que le clic est bien dans les coordonnees de la grille
        if x>=(longueur//2)-350 and x<=(longueur//2)+350:
            #on place le bouton annuler seulement si on a pose des jetons
            bouton_annuler.grid(column=1,row=3)
            colonne = int((x-(longueur*0.3125))//100)
            #on cherche la derniere ligne vide pour poser le jeton
            for i in range(0,6):
                if grille[i][colonne]==0:
                    ligne=i
            #on actualise la grille
            grille[ligne][colonne]=joueur
            #enregistre les coordonnees du jeton placé
            coordonnees.append([ligne,colonne])
            #coordonnees pour placer les jetons
            x1,x2=colonne*100+((longueur//2)-350),colonne*100+((longueur//2)-250)
            y1,y2=ligne*100,ligne*100+100
            canvas2.unbind("<Button-1>")
            #on dessine les jetons
            if joueur==1:
                jeton=canvas2.create_oval(x1+ecart,100-ecart,x2-ecart,ecart,fill="yellow",width=3,outline="#000000")
                for i in range(ligne * 10):
                    canvas2.move(jeton, 0, 10)
                    time.sleep(0.01)
                    canvas2.update()
                #enregistre le dernier jeton créé
                historique.append(jeton)
                #on verifie si la partie est finie
                verification(joueur)
                #on change le joueur
                joueur=2
            else:
                jeton=canvas2.create_oval(x1+ecart,100-ecart,x2-ecart,ecart,fill="red",width=3,outline="#000000")
                for i in range(ligne * 10):
                    canvas2.move(jeton, 0, 10)
                    time.sleep(0.01)
                    canvas2.update()
                #enregistre le dernier jeton créé
                historique.append(jeton)
                #on verifie si la partie est finie
                verification(joueur)
                #on change le joueur
                joueur=1
            canvas2.bind("<Button-1>",clic)
            #on actualise le nombre total de jetons
            total_grille+=1
            #on actualise le texte
            text_joueur.config(text="C'est au tour du joueur : "+nom_joueur(joueur),fg=couleur_joueur(joueur),font=("Arial", 40))

#fonction qui dessine la grille chargee
def dessiner():
    global joueur,total_grille,victoire
    ecart=15
    #coordonnees pour placer les jetons
    for ligne in range(len(grille)):
        for colonne in range(len(grille[ligne])):
            x1,x2=colonne*100+((longueur//2)-350),colonne*100+((longueur//2)-250)
            y1,y2=ligne*100,ligne*100+100
            if grille[ligne][colonne]==1:
                canvas2.create_oval(x1+ecart,y1+ecart,x2-ecart,y2-ecart,fill="yellow",width=3,outline="#000000")
                #on actualise le nombre total de jetons
                total_grille+=1
            elif grille[ligne][colonne]==2:
                canvas2.create_oval(x1+ecart,y1+ecart,x2-ecart,y2-ecart,fill="red",width=3,outline="#000000")
                #on actualise le nombre total de jetons
                total_grille+=1

#fonction qui affiche la couleur en string du joueur actuel
def nom_joueur(joueur):
    if joueur==1:
        nom="Jaune"
    elif joueur==2:
        nom="Rouge"
    return nom

#fonction qui renvoie la couleur en hexadecimal du joueur a afficher
def couleur_joueur(joueur):
    if joueur==1:
        #jaune
        couleur="#e0d31b"
    elif joueur==2:
        #rouge
        couleur="#cc2121"
    return couleur

#fonction qui verifie si la partie est finie
def verification(joueur):
    global victoire,gagnant,bouton_sauvegarder
    #on cree une liste pour verifie si il a victoire peut importe le cas
    verif=[]
    #verification verticale
    for ligne in range(3):
        for colonne in range(7):
            if grille[ligne][colonne]==joueur and grille[ligne+1][colonne]==joueur and grille[ligne+2][colonne]==joueur and grille[ligne+3][colonne]==joueur:
                verif.append("end")

    #verification horizontale
    for ligne in range(6):
        for colonne in range(4):
            if grille[ligne][colonne]==joueur and grille[ligne][colonne+1]==joueur and grille[ligne][colonne+2]==joueur and grille[ligne][colonne+3] == joueur:
                verif.append("end")

    #verification diagonale
    for ligne in range(3):
        for colonne in range(4):
            if grille[ligne][colonne]==joueur and grille[ligne+1][colonne+1]==joueur and grille[ligne+2][colonne+2]==joueur and grille[ligne+3][colonne+3]==joueur:
                verif.append("end")
    for ligne in range(3,6):
        for colonne in range(4):
            if grille[ligne][colonne]==joueur and grille[ligne-1][colonne+1]==joueur and grille[ligne-2][colonne+2]==joueur and grille[ligne-3][colonne+3]==joueur:
                verif.append("end")

    #verification du nombre total de jetons
    if total_grille==42:
        verif.append("end")

    if "end" in verif:
        if total_grille==42:
            gagnant=None
        else:
            gagnant=joueur
            bouton_sauvegarder.grid_forget()
        victoire=True
        fin_partie()
    else:
        victoire=False
        gagnant=None

#fonction qui affiche le resultat  de la partie finie
def fin_partie():
    global text_fin1,text_fin2
    #on enleve le texte du tour du joueur
    text_joueur.grid_forget()
    #on affiche les textes de fin
    text_fin1.config(text="La partie est terminée !",font=("Arial",int(longueur*0.02)),fg="#56bd17",pady=10)
    text_fin1.grid(column=1,row=1)
    if gagnant!=None:
        text_fin2.config(text=("Le joueur "+nom_joueur(gagnant)+" a gagné !"),fg=couleur_joueur(gagnant),font=("Arial",int(longueur*0.02)),pady=10)
    else:
        text_fin2.config(text="Il y a match nul !",font=("Arial",int(longueur*0.02)),pady=10)
    text_fin2.grid(column=1,row=2)

#fonction du bouton pour retourner au menu pendant une partie
def retour_menu():
    fermer_fenetre(canvas)
    fermer_fenetre(canvas2)
    start()

"""Programme principal"""

start()

tk.mainloop()