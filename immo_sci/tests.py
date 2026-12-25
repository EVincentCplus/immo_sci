from django.contrib.auth import get_user_model
from django.test import TestCase


class ProjectTests(TestCase):
    def test_home(self):
        self.assertContains(self.client.get("/"), 'href="/admin/"')

    def test_health(self):
        response = self.client.get("/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_admin_requires_staff(self):
        self.assertRedirects(self.client.get("/admin/"), "/admin/login/?next=/admin/")
        staff = get_user_model().objects.create_user(username="staff", is_staff=True)
        self.client.force_login(staff)
        self.assertEqual(self.client.get("/admin/").status_code, 200)
