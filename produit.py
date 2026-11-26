class Produit:
    def __init__(self, id, nom, prix):
        self.id = id
        self.nom = nom
        self.prix = prix

    def __str__(self):
        return f"ID: {self.id} | Produit: {self.nom} | Prix: {self.prix:.2f} DH"
