
from dataclasses import dataclass, asdict, replace
import json


# 1. Creation de la classe Livre
@dataclass(frozen=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    # 2. Transformer le livre en JSON
    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    # 3. Creer un nouveau livre avec un prix reduit
    def promo(self, prix_reduit):
        if prix_reduit <= 0:
            raise ValueError("Le prix doit etre positif.")

        return replace(self, prix=prix_reduit)

    # 4. Charger un livre depuis JSON
    @classmethod
    def from_json(cls, chaine):
        donnees = json.loads(chaine)
        return cls(**donnees)


# 5. Programme principal
if __name__ == "__main__":

    # Creation d'un livre
    livre = Livre("1984", "George Orwell", 1949, 9.90)

    # Affichage JSON
    print("Livre en JSON :")
    print(livre.to_json())

    # Promotion
    livre_promo = livre.promo(7.90)

    print("\nPrix original :", livre.prix)
    print("Prix promotionnel :", livre_promo.prix)

    # Chargement depuis JSON
    texte = livre.to_json()
    nouveau_livre = Livre.from_json(texte)

    print("\nLivre charge depuis JSON :")
    print(nouveau_livre)

    # Comparaison de deux livres
    livre2 = Livre("Le Petit Prince", "Antoine de Saint-Exupery", 1943, 7.50)

    print("\nComparaison :")
    print(livre == nouveau_livre)

    # Tri par prix croissant
    livres = [livre, livre2, livre_promo]

    livres_tries = sorted(livres, key=lambda l: l.prix)

    print("\nLivres tries par prix :")

    for l in livres_tries:
        print(l.titre, "-", l.prix, "€")
