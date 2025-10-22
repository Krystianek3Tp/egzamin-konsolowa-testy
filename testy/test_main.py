import unittest
from main import szyfruj


class TestSzyfrCezara(unittest.TestCase):

    def test_dane_podstawowe(self):
        wynik = szyfruj("abc", 3)
        self.assertEqual(wynik, "def")

    def test_zawijanie(self):
        wynik = szyfruj("xyz", 3)
        self.assertEqual(wynik, "abc")

    def test_odszyfrowanie(self):
        wynik = szyfruj("def", -3)
        self.assertEqual(wynik, "abc")

    def test_duzy_klucz(self):
        wynik = szyfruj("abc", 29) 
        self.assertEqual(wynik, "def")

    def test_spacja(self):
        wynik = szyfruj("ab cd", 2)
        self.assertEqual(wynik, "cd ef")


if __name__ == "__main__":
    unittest.main()
