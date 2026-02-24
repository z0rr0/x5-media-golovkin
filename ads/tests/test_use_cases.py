from django.http import Http404
from django.test import TestCase

from ads.models import Ad, Banner, Campaign, User
from ads.use_cases.ads import (
    create_ad_for_campaign,
    delete_ad,
    get_ad_for_campaign,
    get_ads_for_campaign,
    update_ad,
)
from ads.use_cases.banners import (
    create_banner_for_ad,
    delete_banner,
    get_banner_for_ad,
    get_banners_for_ad,
    update_banner,
)
from ads.use_cases.campaigns import (
    create_campaign_for_user,
    delete_campaign,
    get_campaign_for_user,
    get_campaigns_for_user,
    update_campaign,
)


class CampaignUseCaseTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="u1", password="pass12345", position="Manager")
        self.other_user = User.objects.create_user(username="u2", password="pass12345", position="Analyst")
        self.campaign = Campaign.objects.create(
            name="C1",
            user=self.user,
            start_date="2026-02-24",
            end_date="2026-03-01",
            budget="100.00",
            strategy=Campaign.Strategy.EVEN,
            targeting={},
        )
        self.other_campaign = Campaign.objects.create(
            name="C2",
            user=self.other_user,
            start_date="2026-02-24",
            end_date="2026-03-01",
            budget="200.00",
            strategy=Campaign.Strategy.EVEN,
            targeting={},
        )

    def test_get_campaigns_for_user_filters_by_owner(self):
        result_ids = list(get_campaigns_for_user(self.user).values_list("id", flat=True))
        self.assertEqual(result_ids, [self.campaign.id])

    def test_create_update_delete_campaign(self):
        created = create_campaign_for_user(
            self.user,
            {
                "name": "Created",
                "start_date": "2026-03-01",
                "end_date": "2026-03-10",
                "budget": "300.00",
                "strategy": Campaign.Strategy.EVEN,
                "targeting": {"k": "v"},
            },
        )
        self.assertEqual(created.user_id, self.user.id)

        updated = update_campaign(created, {"name": "Updated"})
        self.assertEqual(updated.name, "Updated")

        delete_campaign(updated)
        self.assertFalse(Campaign.objects.filter(id=updated.id).exists())

    def test_get_campaign_for_user_raises_on_foreign(self):
        with self.assertRaises(Http404):
            get_campaign_for_user(self.user, self.other_campaign.id)


class AdUseCaseTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="u1", password="pass12345", position="Manager")
        self.other_user = User.objects.create_user(username="u2", password="pass12345", position="Analyst")
        self.campaign = Campaign.objects.create(
            name="C1",
            user=self.user,
            start_date="2026-02-24",
            end_date="2026-03-01",
            budget="100.00",
            strategy=Campaign.Strategy.EVEN,
            targeting={},
        )
        self.other_campaign = Campaign.objects.create(
            name="C2",
            user=self.other_user,
            start_date="2026-02-24",
            end_date="2026-03-01",
            budget="200.00",
            strategy=Campaign.Strategy.EVEN,
            targeting={},
        )
        self.ad = Ad.objects.create(
            name="A1",
            campaign=self.campaign,
            placement=Ad.Placement.SITE,
            url="https://example.com",
            text="text",
        )
        self.other_ad = Ad.objects.create(
            name="A2",
            campaign=self.other_campaign,
            placement=Ad.Placement.APP,
            url="https://example.org",
            text="text",
        )

    def test_get_ads_for_campaign_filters_by_owner_and_campaign(self):
        result_ids = list(get_ads_for_campaign(self.user, self.campaign.id).values_list("id", flat=True))
        self.assertEqual(result_ids, [self.ad.id])

    def test_create_update_delete_ad(self):
        created = create_ad_for_campaign(
            self.campaign,
            {
                "name": "Created Ad",
                "placement": Ad.Placement.STORE_SCREEN,
                "url": "https://new.example.com",
                "text": "new",
            },
        )
        self.assertEqual(created.campaign_id, self.campaign.id)

        updated = update_ad(created, {"name": "Updated Ad"})
        self.assertEqual(updated.name, "Updated Ad")

        delete_ad(updated)
        self.assertFalse(Ad.objects.filter(id=updated.id).exists())

    def test_get_ad_for_campaign_raises_on_foreign(self):
        with self.assertRaises(Http404):
            get_ad_for_campaign(self.user, self.other_campaign.id, self.other_ad.id)


class BannerUseCaseTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="u1", password="pass12345", position="Manager")
        self.other_user = User.objects.create_user(username="u2", password="pass12345", position="Analyst")
        self.campaign = Campaign.objects.create(
            name="C1",
            user=self.user,
            start_date="2026-02-24",
            end_date="2026-03-01",
            budget="100.00",
            strategy=Campaign.Strategy.EVEN,
            targeting={},
        )
        self.other_campaign = Campaign.objects.create(
            name="C2",
            user=self.other_user,
            start_date="2026-02-24",
            end_date="2026-03-01",
            budget="200.00",
            strategy=Campaign.Strategy.EVEN,
            targeting={},
        )
        self.ad = Ad.objects.create(
            name="A1",
            campaign=self.campaign,
            placement=Ad.Placement.SITE,
            url="https://example.com",
            text="text",
        )
        self.other_ad = Ad.objects.create(
            name="A2",
            campaign=self.other_campaign,
            placement=Ad.Placement.APP,
            url="https://example.org",
            text="text",
        )
        self.banner = Banner.objects.create(
            ad=self.ad,
            external_id="b-1",
            width=100,
            height=100,
            file="banners/test1.png",
            status=Banner.Status.ACTIVE,
        )
        self.other_banner = Banner.objects.create(
            ad=self.other_ad,
            external_id="b-2",
            width=120,
            height=120,
            file="banners/test2.png",
            status=Banner.Status.ACTIVE,
        )

    def test_get_banners_for_ad_filters_by_owner_and_ad(self):
        result_ids = list(get_banners_for_ad(self.user, self.ad.id).values_list("id", flat=True))
        self.assertEqual(result_ids, [self.banner.id])

    def test_create_update_delete_banner(self):
        created = create_banner_for_ad(
            self.ad,
            {
                "external_id": "b-3",
                "width": 300,
                "height": 250,
                "file": "banners/test3.png",
                "status": Banner.Status.ACTIVE,
            },
        )
        self.assertEqual(created.ad_id, self.ad.id)

        updated = update_banner(created, {"status": Banner.Status.ARCHIVED})
        self.assertEqual(updated.status, Banner.Status.ARCHIVED)

        delete_banner(updated)
        self.assertFalse(Banner.objects.filter(id=updated.id).exists())

    def test_get_banner_for_ad_raises_on_foreign(self):
        with self.assertRaises(Http404):
            get_banner_for_ad(self.user, self.other_ad.id, self.other_banner.id)
