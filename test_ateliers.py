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

    def test_complet(self):
        sortie = StringIO()
        with redirect_stdout(sortie):
            afficher(self.lignes)
        self.assertIn("Couture | complet", sortie.getvalue())
