import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from ateliers import afficher, charger, places


class TestAteliers(unittest.TestCase):
    def setUp(self):
        self.lignes = charger(Path(__file__).with_name("ateliers.csv"))

    def test_import(self):
        self.assertEqual(len(self.lignes), 4)
        self.assertIn("Photo, niveau débutant", [a["atelier"] for a in self.lignes])

    def test_disponibilites(self):
        self.assertEqual(places({"capacite": "10", "inscrits": "7"}), 3)

    def test_libelles_des_places(self):
        sortie = StringIO()
        with redirect_stdout(sortie):
            afficher(self.lignes)
        lignes = sortie.getvalue().splitlines()
        self.assertIn("2027-03-12 | Réparation vélo | 1 place", lignes)
        self.assertIn("2027-03-12 | Céramique | 3 places", lignes)
        self.assertIn("2027-03-08 | Couture | complet", lignes)

    def test_surreservation_affiche_complet(self):
        sortie = StringIO()
        with redirect_stdout(sortie):
            afficher([{"date": "2027-03-02", "atelier": "Peinture", "capacite": "8", "inscrits": "10"}])
        self.assertEqual(sortie.getvalue(), "2027-03-02 | Peinture | complet\n")
