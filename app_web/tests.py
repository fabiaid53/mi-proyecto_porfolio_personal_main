from django.test import TestCase


class InicioViewTests(TestCase):
    def test_inicio_muestra_portfolio(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Fabiana")
        self.assertContains(response, "AWS Cloud Fundamentals")
