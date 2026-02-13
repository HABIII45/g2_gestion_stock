import mysql.connector
connexion=mysql.connector.connect(
    host='localhost',
    user='admin',
    password='admin123',
    database='gestion_desproduits_G2'
)
if connexion.is_connected():
    print("connexion etabli")
    
curseur=connexion.cursor()

#----------------------------------ajouter categorie ----------------------------------
def ajouter_categories():
    while True:
        
        
         nom_categorie=input("ajouter une categorie: ").strip()
         categories_valides = ["informatique", "Papeterie", "Mobilier"]
         print("Voici les categories valides: ",categories_valides)
         if nom_categorie not in categories_valides:
             print("Catégorie non autorisée")
             continue

         
         curseur.execute("SELECT COUNT(*) FROM categories WHERE nom_categorie = %s", (nom_categorie,))
         existe = curseur.fetchone()[0]

         if existe:
            print("Cette catégorie existe déjà. Veuillez en saisir une autre.")
            continue
           
         sql="""INSERT INTO categories (nom_categorie) values (%s)"""
         curseur.execute(sql,(nom_categorie,)) 
         
         connexion.commit()
         break
#ajouter_categories()



         
         

#------------------------------------------------ajouter produits------------------------------
def ajouter_produits():
    while True:
        
            print("voici les categories disponibles avec leur id")
            sql="""SELECT id_categorie,nom_categorie FROM categories"""
            curseur.execute(sql)
            affichage=curseur.fetchall()
            for c in affichage:
                print(c)
            
            print("saisir les informations requises dans la table produits")
            id_categorie=input("id_categorie:").strip()
            if not id_categorie.isnumeric():
                 print("ID invalide.")
                 continue
            id_categorie = int(id_categorie)
            nom_produit=input("nom produit : ").strip()
            if not nom_produit.replace(" ", "").isalpha():
             print("Le nom doit être composé uniquement de lettres.")
             continue
            prix=input("prix: ").strip()
            if not prix.isnumeric():
             print("ID invalide.")
             continue
            prix= int(prix)
            
            
            disponibilitee=input("disponibilité(entree/sortie): ").strip()
            dispo=["entree","sortie"]
            if disponibilitee not in  dispo:
                print("non pris en charge")
                continue
                
            sql_produit="""INSERT INTO produits (nom_produit,prix,disponibilitee,id_categorie) values (%s,%s,%s,%s)"""
            valeurs=(nom_produit,prix,disponibilitee,id_categorie,)
            curseur.execute(sql_produit,valeurs)
            
           
            connexion.commit()
            print("produit ajouté avec succès")
            break
ajouter_produits()  

#--------------------------------------afficher  l'ensemble des produits-----------------------------------
def afficher_produits():
    sql="""SELECT id_produit,nom_produit,qtite,disponibilitee FROM produits """ 
    curseur.execute(sql)  
    affichage= curseur.fetchall()
    for id_produit ,nom_produit,qtite,disponibilitee in affichage:
        print(f"id: {id_produit:<5} nom:{nom_produit:<5} qtitee: {qtite:<5} disponiblité: {disponibilitee}")
    
#---------------------------------afficher un produit----------------------------------
def afficher_un_produit():
  while True:
    id_produit=input("saisir l'id du produit que vous recherchez : ")
    if not id_produit.isnumeric():
       print("ID invalide.")
       continue
    id_produit = int(id_produit)
    sql="""SELECT id_produit,nom_produit,qtite,disponibilitee FROM produits where id_produit=%s """ 
    curseur.execute(sql,(id_produit,))  
    affichage= curseur.fetchall()
    for id_produit ,nom_produit,qtite,disponibilitee in affichage:
        print(f"id: {id_produit:<5} nom:{nom_produit:<5} qtitee: {qtite:<5} disponiblité: {disponibilitee}")        
          
#-------------------------supprimer un produit-------------------------------------------
def supprimer_produits():
 while True:
    id_produit=input("Editer l'id du produit à supprimer : ")
    if not id_produit.isnumeric():
       print("ID invalide.")
       continue
    id_produit = int(id_produit)
    sql="""DELETE FROM produits where id_produit=%s"""
    curseur.execute(sql,(id_produit,))
    connexion.commit()
  
    print(f"Le produit avec l'id {id_produit} a été supprimé avec succès!")
        
#---------------------------------mettre a jour de la quantité d'un produit--------------------------
def mettre_a_jour(id_produit,qtite):
 
    
   
    
    sql="""UPDATE produits set qtite=%s where id_produit=%s"""
    curseur.execute(sql,(qtite,id_produit))
    connexion.commit()
    
    print(f"l'id du produit {id_produit} a été mis a jour avec succès!")
        
    
    
  

     
#------------------------------------ Mouvements ----------------------------------------

def mouvements():
    while True:
       
        print("voici les produits")
        afficher_produits()
        id_produit=input("Donner l'id d'un produit: ")
        if not id_produit.isnumeric():
         print("ID invalide.")
         continue
        id_produit = int(id_produit)
        sql="""select qtite from produits where id_produit=%s"""
        curseur.execute(sql,(id_produit,))
        affichage=curseur.fetchall()
        for qtite in affichage:
            print(qtite[0])
        date=input("date: ")
        operation=input("opération: ")
        if operation=='entree':
            print(f"Vous souhaiter ajouter une quantité à ce produit:")
           
            
           
            
        
            quantitee=int(input("Donner la quantité à ajouter :  "))
           
            qtite=qtite[0]+quantitee
            
            print("le stock a ete réalimenté avec succes")
        elif operation=='sortie':
            quantitee=int(input("Donner la quantité à retirer :  "))
            qtite=qtite[0]-quantitee
            print("le stock a ete débité avec succes")
        else:
            print("ce choix n existe pas!")
            break
        
        sql="""INSERT INTO mouvements (date_mouvement,operation,quantitee,id_produit) values(%s,%s,%s,%s)"""
        valeurs=(date,operation,qtite,id_produit)
        curseur.execute(sql,valeurs)
        connexion.commit()
        mettre_a_jour(id_produit,qtite)
        
        
        break
#mouvements()

#--------------------------------historique-------------------------------------------------
def historique():
    while True:
        print("==== Historique ====")
        sql="""select produits.nom_produit,mouvements.quantitee,mouvements.operation
        from produits
        join mouvements on produits.id_produit=mouvements.id_produit"""
        curseur.execute(sql)
        affichage=curseur.fetchall()
        for nom_produit,quantitee,operation in affichage:
           
            print("")
            print(f"{nom_produit:<5} {quantitee:<5} {operation:<5}")
        break

#historique()



    
#-------------------------------------Menu principal---------------------------------------------
def menu():
 while True:
    print("############---MENU PRINCIPAL---################")
    print("1..Ajouter un produit")
    print("2..Consulter la liste des produits")
    print("3..Rechercher un produit")
    print("4..Supprimer un produit")
    print("5..Ajouter une categorie")
    print("6..Consulter l'historique des entrées et sorties")
    print("7..Ajouter/retirer des produits")
    print("0.Qitter")
    
    choix=input("a vous de choisir : ")
    if choix=='1':
        ajouter_produits()
    elif choix=='2':
        afficher_produits()
    elif choix=='3':
        afficher_un_produit()
    elif choix=='4':
        supprimer_produits()
  
    
    elif choix=='5':
        ajouter_categories()
    elif choix=='6':
        historique()
    elif choix=='7':
         mouvements()
    elif choix=='0':
      print("A bientot!")  
      return
    else:
        print("choix indisponible")
#menu()