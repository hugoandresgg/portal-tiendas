from django.test import SimpleTestCase

from .loader import _strip_html, _telefono, get_catalog


class LoaderTests(SimpleTestCase):
    def setUp(self):
        self.cat = get_catalog()
        self.ids = {t.id for t in self.cat.tiendas}

    def test_descarta_cerradas_y_duplicadas(self):
        self.assertTrue({"T009", "T011", "T012"}.isdisjoint(self.ids))
        self.assertIn("T001", self.ids)

    def test_ciudades_unificadas_y_solo_con_tiendas(self):
        nombres = [c.nombre for c in self.cat.ciudades]
        self.assertEqual(nombres, ["Barranquilla", "Bogotá", "Bucaramanga", "Cali", "Medellín"])
        self.assertNotIn("Pereira", nombres)  # solo tenía una tienda cerrada

    def test_sin_coordenadas_navega_por_direccion(self):
        t7 = next(t for t in self.cat.tiendas if t.id == "T007")
        self.assertFalse(t7.ubicacion_exacta)
        self.assertIn("Circular%2073", t7.maps_url)

    def test_telefonos(self):
        self.assertEqual(_telefono("+57 601 5550105", "Colombia"), ("(601) 555 0105", "+576015550105"))
        self.assertEqual(_telefono("3105550103", "Colombia")[1], "+573105550103")
        self.assertEqual(_telefono("12345", "Colombia"), ("", ""))

    def test_html_fuera(self):
        self.assertEqual(_strip_html("<script>alert('x')</script> Parqueadero"), "Parqueadero")


class ViewTests(SimpleTestCase):
    def test_pagina_y_cabeceras(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertNotContains(r, "<script>alert")
        self.assertIn("script-src 'self'", r["Content-Security-Policy"])
        self.assertEqual(r["X-Frame-Options"], "DENY")

    def test_ciudad_invalida_se_ignora(self):
        r = self.client.get("/?ciudad=<script>x</script>")
        self.assertEqual(r.status_code, 200)
        self.assertNotContains(r, "<script>x")
        self.assertEqual(r.context["total"], 9)  # nada filtrado
        self.assertEqual(r.context["ciudad_activa"], "")

    def test_ciudad_valida_filtra(self):
        r = self.client.get("/?ciudad=cali")
        self.assertEqual(r.context["total"], 3)

    def test_solo_get(self):
        self.assertEqual(self.client.post("/").status_code, 405)
