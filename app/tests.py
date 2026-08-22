from django.test import TestCase
from .models import Profile, Post
from django.urls import reverse

# Create your tests here.
def create_profile(name):
        return Profile.objects.create(name=name)

class ProfileIndexViewTests(TestCase):
    def test_no_profiles(self):
        response = self.client.get(reverse("app:index"))
        self.assertContains(response, "No profiles available")
        self.assertQuerySetEqual(response.context["profiles"], [])

    def test_multiple_profiles(self):
        p1 = create_profile("neha")
        p2 = create_profile("pooja")
        response = self.client.get(reverse("app:index"))
        self.assertQuerySetEqual(
            response.context["profiles"],
            [p1, p2], ordered=False
        )

class ProfileDetailViewTests(TestCase):
    def test_existing_profile(self):
        profile = create_profile("karuna")
        url = reverse("app:detail", args=(profile.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, profile.name)

    def test_nonexisting_profile(self):
        url = reverse("app:detail", args=(99999,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)