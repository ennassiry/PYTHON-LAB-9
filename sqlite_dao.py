import sqlite3
from produit import Produit
from client import Client


class SQLiteDAO:
    def __init__(self, db_name="boutique.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.creer_tables()

    def creer_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix REAL NOT NULL CHECK (prix >= 0)
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)
        self.conn.commit()

    def ajouter_produit(self, produit):
        self.cursor.execute(
            "INSERT INTO produits (nom, prix) VALUES (?, ?)",
            (produit.nom, produit.prix)
        )
        self.conn.commit()

    def lister_produits(self):
        self.cursor.execute("SELECT id, nom, prix FROM produits ORDER BY id")
        return [Produit(*ligne) for ligne in self.cursor.fetchall()]

    def ajouter_client(self, client):
        self.cursor.execute(
            "INSERT INTO clients (nom, email) VALUES (?, ?)",
            (client.nom, client.email)
        )
        self.conn.commit()

    def lister_clients(self):
        self.cursor.execute("SELECT id, nom, email FROM clients ORDER BY id")
        return [Client(*ligne) for ligne in self.cursor.fetchall()]

    def rechercher_client(self, email):
        self.cursor.execute(
            "SELECT id, nom, email FROM clients WHERE email = ?",
            (email,)
        )
        ligne = self.cursor.fetchone()
        return Client(*ligne) if ligne else None

    def modifier_prix(self, id, nouveau_prix):
        self.cursor.execute(
            "UPDATE produits SET prix = ? WHERE id = ?",
            (nouveau_prix, id)
        )
        self.conn.commit()
        return self.cursor.rowcount > 0

    def fermer(self):
        self.cursor.close()
        self.conn.close()
