
from dataclasses import dataclass, asdict
import json
import math


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    # 1. Validation des attributs
    def __post_init__(self):

        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre est obligatoire.")

        if not isinstance(self.realisateur, str) or not self.realisateur.strip():
            raise ValueError("Le realisateur est obligatoire.")

        if type(self.annee) is not int or self.annee <= 0:
            raise ValueError("L'annee doit etre un entier positif.")

        if type(self.note) not in (int, float):
            raise TypeError("La note doit etre numerique.")

        if not math.isfinite(self.note) or not 0 <= self.note <= 10:
            raise ValueError("La note doit etre comprise entre 0 et 10.")

    # 2. Conversion en JSON
    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    # 3. Verifier si le film est un classique
    def est_classique(self):
        return self.annee < 2000

    # 4. Chargement depuis JSON
    @classmethod
    def from_json(cls, chaine):
        donnees = json.loads(chaine)
        return cls(**donnees)

    # 5. Comparaison selon la note
    def __lt__(self, autre):
        if not isinstance(autre, Film):
            return NotImplemented

        return self.note < autre.note


# 6. Gestion des films favoris
def favoris_to_json(favoris):
    return json.dumps(
        [asdict(film) for film in favoris],
        ensure_ascii=False
    )


def favoris_from_json(chaine):
    donnees = json.loads(chaine)
    return [Film(**film) for film in donnees]
