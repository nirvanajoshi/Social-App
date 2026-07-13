from django.test import TestCase
from django.urls import reverse


class BackendViewTests(TestCase):
    def test_login_page_renders(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_signup_page_renders(self):
        response = self.client.get(reverse('signup'))
        self.assertEqual(response.status_code, 200)

    def test_feed_requires_login(self):
        response = self.client.get(reverse('feed'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('login'), response.url)
