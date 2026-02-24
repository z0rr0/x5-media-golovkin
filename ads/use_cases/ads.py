from django.shortcuts import get_object_or_404

from ads.models import Ad, Campaign


def get_campaign_for_ads(user, campaign_pk: int):
    return get_object_or_404(Campaign, pk=campaign_pk, user=user)


def get_ads_for_campaign(user, campaign_pk: int):
    return Ad.objects.filter(campaign__user=user, campaign_id=campaign_pk).order_by("id")


def get_ad_for_campaign(user, campaign_pk: int, ad_pk: int):
    return get_object_or_404(
        Ad,
        pk=ad_pk,
        campaign_id=campaign_pk,
        campaign__user=user,
    )


def create_ad_for_campaign(campaign: Campaign, validated_data: dict):
    return Ad.objects.create(campaign=campaign, **validated_data)


def update_ad(ad: Ad, validated_data: dict):
    for field, value in validated_data.items():
        setattr(ad, field, value)
    ad.save()
    return ad


def delete_ad(ad: Ad):
    ad.delete()
