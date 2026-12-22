import pandas as pd 

emprunts = pd.read_csv("emprunts.csv") # importer un fichier csv
lecteurs = pd.read_csv("lecteurs.csv")
livres = pd.read_csv("livres.csv")

#print(lecteurs.head, emprunts.head, livres.head) # voir si les fichiers sont bien lu 


# exo 1 
# on utilise len() pour avoir le nombre total de lecteurs
total_lecteurs = len(lecteurs)
# print(total_lecteurs)

# exo 2
# on utilise len() pour avoir le nombre total de lecteurs
total_emprunts = len(emprunts)
# print(total_emprunts)

# exo 3
# on join la table emprunts avec lecteurs puis on groupby "nom" groupes les lecteurs puis on size pour avoir le nombre exacte d'emprunts par lecteurs
emprunts_lecteurs = emprunts.merge(
    lecteurs,
    left_on= "lecteur_id", # la clé dans la table de gauche (emprunts) la table sur la quelle on attaque
    right_on= "id",         # la clé dans la table de droite (lecteur) la table sur la quelle on va join
)

emprunts_by_lecteurs = emprunts_lecteurs.groupby("nom").size()
# print(emprunts_by_lecteurs)


# exo 4 
# ici on print le groupby pour récupérer le groupe de lecteurs et on donne une condition pour voir ceux qui on emprunter plus de 3 livres
# print(emprunts_by_lecteurs[emprunts_by_lecteurs > 3])


# exo 5
#  ici je créer une variable dedans je groupby dans la table livres le genre et je calcule la somme des nombres d'exemplaire
livres_exemplaire = livres.groupby("genre")["nombre_exemplaires"].sum()
# print(livres_exemplaire)

#  exo 6 
# ici on tranforme les dates en format date car c'est en string en csv et ensuite on fait une variable pour calculer la date retour - la date d'emprunts et on fait la moyenne avec dt.days.mean  
emprunts["date_emprunt"] = pd.to_datetime(emprunts["date_emprunt"])
emprunts["date_retour"] = pd.to_datetime(emprunts["date_retour"])

duree_moyenne = (emprunts["date_retour"] - emprunts["date_emprunt"]).dt.days.mean()
# print(duree_moyenne)

# exo 7 
# ici on join la table emprunts et lecteurs, on soustrait les deux dates, le resultat ranger dans une colonne qu'on a nommé duree, ensuite on fait une variable dedans on groupby par nom et on fait la moyenne de la duree pour chaque lecteur avec mean
emprunts_lecteurs["duree"] = (
    pd.to_datetime(emprunts_lecteurs["date_retour"])
    - pd.to_datetime(emprunts_lecteurs["date_emprunt"])
).dt.days
lecteur_by_lecteur = emprunts_lecteurs.groupby("nom")["duree"].mean()

# print(lecteur_by_lecteur)


# exo 8
# on commence par utiliser la fonction qui nous fait join les tables emprunts et lecteurs puis on groupby par le nom et on choisis la colonne date_emprunt et on la count pour avoir le nombre exact d'emprunt par lecteur puis on utilise sort_values(ascending=False) pour le classer en descendant 
lecteur_emprunt_classement = emprunts_lecteurs.groupby("nom")["date_emprunt"].count().sort_values(ascending=False)
# print(lecteur_emprunt_classement)