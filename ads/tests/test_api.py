from django.contrib.auth.models import Permission
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from ads.models import Ad, Banner, Campaign, User


class APITestCase(TestCase):
    @staticmethod
    def _grant_permissions(user, codenames):
        perms = Permission.objects.filter(codename__in=codenames)
        user.user_permissions.add(*perms)

    def setUp(self):
        self.user = User.objects.create_user(
            username="user1",
            password="pass12345",
            position="Manager",
        )
        self.other_user = User.objects.create_user(
            username="user2",
            password="pass12345",
            position="Analyst",
        )

        self._grant_permissions(
            self.user,
            [
                "view_campaign",
                "add_campaign",
                "change_campaign",
                "delete_campaign",
                "view_ad",
                "add_ad",
                "change_ad",
                "delete_ad",
                "view_banner",
                "add_banner",
                "change_banner",
                "delete_banner",
            ],
        )
        self._grant_permissions(
            self.other_user,
            ["view_campaign", "view_ad", "view_banner"],
        )

        self.user_campaign = Campaign.objects.create(
            name="User Campaign",
            user=self.user,
            start_date="2026-02-24",
            end_date="2026-03-01",
            budget="1000.00",
            strategy=Campaign.Strategy.EVEN,
            targeting={"age": ["25-35"]},
        )
        self.other_campaign = Campaign.objects.create(
            name="Other Campaign",
            user=self.other_user,
            start_date="2026-02-24",
            end_date="2026-03-01",
            budget="500.00",
            strategy=Campaign.Strategy.EVEN,
            targeting={},
        )
        self.user_ad = Ad.objects.create(
            name="User Ad",
            campaign=self.user_campaign,
            placement=Ad.Placement.SITE,
            url="https://example.com",
            text="ad text",
        )

        self.client_auth = APIClient()
        self.client_auth.force_authenticate(user=self.user)

    def test_campaign_list_requires_auth(self):
        response = self.client.get(reverse("api_campaign_list"))
        self.assertIn(response.status_code, {status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN})

    def test_campaign_list_returns_only_current_user_data(self):
        response = self.client_auth.get(reverse("api_campaign_list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["id"], self.user_campaign.id)

    def test_campaign_create_sets_owner_from_request_user(self):
        payload = {
            "name": "Created by API",
            "start_date": "2026-03-01",
            "end_date": "2026-03-10",
            "budget": "3000.00",
            "strategy": Campaign.Strategy.EVEN,
            "targeting": {"abc": True},
            # Проверяем, что переданный user игнорируется.
            "user": self.other_user.id,
        }
        response = self.client_auth.post(reverse("api_campaign_list"), payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        created = Campaign.objects.get(id=response.data["id"])
        self.assertEqual(created.user_id, self.user.id)

    def test_ad_detail_for_foreign_campaign_returns_404(self):
        foreign_ad = Ad.objects.create(
            name="Other Ad",
            campaign=self.other_campaign,
            placement=Ad.Placement.APP,
            url="https://example.org",
            text="other text",
        )
        response = self.client_auth.get(
            reverse(
                "api_ad_detail",
                kwargs={"campaign_pk": self.other_campaign.id, "pk": foreign_ad.id},
            )
        )
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_banner_create_supports_file_upload(self):
        payload = {
            "external_id": "ext-001",
            "width": 300,
            "height": 250,
            "status": Banner.Status.ACTIVE,
            "file": SimpleUploadedFile("banner.png", b"fakepngcontent", content_type="image/png"),
        }
        response = self.client_auth.post(
            reverse("api_banner_list", kwargs={"ad_pk": self.user_ad.id}),
            payload,
            format="multipart",
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Banner.objects.filter(id=response.data["id"], ad=self.user_ad).exists())
