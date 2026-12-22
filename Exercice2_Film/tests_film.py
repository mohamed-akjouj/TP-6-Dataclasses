
import unittest
from film import Film, favoris_to_json, favoris_from_json


class TestFilm(unittest.TestCase):

    # 1. Creation d'un film
    def test_creation_film(self):
        film = Film("Inception", "Christopher Nolan", 2010, 9.0)

        self.assertEqual(film.titre, "Inception")
        self.assertEqual(film.note, 9.0)

    # 2. Test de l'immuabilite
    def test_immutabilite(self):
        film = Film("Titanic", "James Cameron", 1997, 8.5)

        with self.assertRaises(AttributeError):
            film.note = 9.0

    # 3. Test du film classique
    def test_est_classique(self):
        film = Film("Titanic", "James Cameron", 1997, 8.5)

        self.assertTrue(film.est_classique())

    # 4. Test d'un film recent
    def test_film_recent(self):
        film = Film("Inception", "Christopher Nolan", 2010, 9.0)

        self.assertFalse(film.est_classique())

    # 5. Test de conversion JSON
    def test_to_json(self):
        film = Film("Inception", "Christopher Nolan", 2010, 9.0)

        texte = film.to_json()

        self.assertIn("Inception", texte)
        self.assertIn("Christopher Nolan", texte)

    # 6. Test de chargement JSON
    def test_from_json(self):
        texte = '{"titre":"Inception","realisateur":"Christopher Nolan","annee":2010,"note":9.0}'

        film = Film.from_json(texte)

        self.assertEqual(film.titre, "Inception")
        self.assertEqual(film.note, 9.0)

    # 7. Test de comparaison
    def test_comparaison(self):
        film1 = Film("Film A", "Realisateur A", 2000, 7.0)
        film2 = Film("Film B", "Realisateur B", 2010, 9.0)

        self.assertTrue(film1 < film2)

    # 8. Test du tri
    def test_tri_films(self):
        films = [
            Film("Film A", "Auteur A", 2000, 8.0),
            Film("Film B", "Auteur B", 2001, 6.0),
            Film("Film C", "Auteur C", 2002, 9.0)
        ]

        films_tries = sorted(films)

        self.assertEqual(films_tries[0].note, 6.0)
        self.assertEqual(films_tries[1].note, 8.0)
        self.assertEqual(films_tries[2].note, 9.0)

    # 9. Test note superieure a 10
    def test_note_invalide(self):
        with self.assertRaises(ValueError):
            Film("Film A", "Auteur A", 2020, 12.0)

    # 10. Test note negative
    def test_note_negative(self):
        with self.assertRaises(ValueError):
            Film("Film A", "Auteur A", 2020, -2.0)

    # 11. Test titre vide
    def test_titre_vide(self):
        with self.assertRaises(ValueError):
            Film("", "Auteur A", 2020, 8.0)

    # 12. Test type invalide
    def test_type_invalide(self):
        with self.assertRaises(TypeError):
            Film("Film A", "Auteur A", 2020, "excellent")

    # 13. Test liste de favoris
    def test_favoris(self):
        films = [
            Film("Inception", "Christopher Nolan", 2010, 9.0),
            Film("Titanic", "James Cameron", 1997, 8.5)
        ]

        texte = favoris_to_json(films)
        resultat = favoris_from_json(texte)

        self.assertEqual(len(resultat), 2)
        self.assertEqual(resultat[0].titre, "Inception")
        self.assertEqual(resultat[1].titre, "Titanic")


if __name__ == "__main__":
    unittest.main()
