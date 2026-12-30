import unittest

from app import crear_pagina, minutos_de_caida


class TestApp(unittest.TestCase):
    def test_minutos_de_caida(self):
        self.assertEqual(minutos_de_caida(99.9), 43.2)

    def test_la_pagina_tiene_titulo(self):
        self.assertIn("Minutos de caída al mes", crear_pagina())


if __name__ == "__main__":
    unittest.main()
