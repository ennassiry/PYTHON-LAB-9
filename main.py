from produit import Produit
from client import Client
from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO


def afficher_menu():
    print("\n========== GESTION DE LA BOUTIQUE ==========")
    print("1. Ajouter un produit")
    print("2. Lister les produits")
    print("3. Ajouter un client")
    print("4. Lister les clients")
    print("5. Rechercher un client par email")
    print("6. Modifier le prix d'un produit")
    print("0. Quitter")


def lire_prix(message):
    prix = float(input(message))
    if prix < 0:
        raise ValueError("Le prix ne peut pas être négatif.")
    return prix


def main():
    dao = None

    print("Choisir la base de données :")
    print("1. SQLite")
    print("2. MySQL")
    base = input("Votre choix : ").strip()

    try:
        if base == "1":
            dao = SQLiteDAO()
            print("Connexion à SQLite réussie.")
        elif base == "2":
            # Modifier ces paramètres si votre configuration MySQL est différente.
            dao = MySQLDAO(host="localhost", user="root", password="", database="boutique")
            print("Connexion à MySQL réussie.")
        else:
            print("Choix invalide.")
            return

        while True:
            afficher_menu()
            choix = input("Votre choix : ").strip()

            try:
                if choix == "1":
                    nom = input("Nom du produit : ").strip()
                    prix = lire_prix("Prix du produit : ")
                    dao.ajouter_produit(Produit(None, nom, prix))
                    print("Produit ajouté avec succès.")

                elif choix == "2":
                    produits = dao.lister_produits()
                    if not produits:
                        print("Aucun produit enregistré.")
                    for produit in produits:
                        print(produit)

                elif choix == "3":
                    nom = input("Nom du client : ").strip()
                    email = input("Email du client : ").strip()
                    dao.ajouter_client(Client(None, nom, email))
                    print("Client ajouté avec succès.")

                elif choix == "4":
                    clients = dao.lister_clients()
                    if not clients:
                        print("Aucun client enregistré.")
                    for client in clients:
                        print(client)

                elif choix == "5":
                    email = input("Email à rechercher : ").strip()
                    client = dao.rechercher_client(email)
                    print(client if client else "Client introuvable.")

                elif choix == "6":
                    id_produit = int(input("ID du produit : "))
                    nouveau_prix = lire_prix("Nouveau prix : ")
                    if dao.modifier_prix(id_produit, nouveau_prix):
                        print("Prix modifié avec succès.")
                    else:
                        print("Aucun produit ne possède cet ID.")

                elif choix == "0":
                    print("Fermeture de l'application.")
                    break

                else:
                    print("Choix invalide.")

            except (ValueError, Exception) as erreur:
                print("Erreur :", erreur)

    except mysql_connector_error() as erreur:
        print("Erreur de connexion MySQL :", erreur)
    except Exception as erreur:
        print("Impossible de démarrer l'application :", erreur)
    finally:
        if dao is not None:
            dao.fermer()


def mysql_connector_error():
    # Retourne une classe d'exception MySQL sans rendre MySQL obligatoire pour SQLite.
    try:
        import mysql.connector
        return mysql.connector.Error
    except ImportError:
        return RuntimeError


if __name__ == "__main__":
    main()
