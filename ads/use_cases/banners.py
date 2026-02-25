from django.shortcuts import get_object_or_404

from ads.models import Ad, Banner


def get_ad_for_banners(user, ad_pk: int):
    return get_object_or_404(Ad, pk=ad_pk, campaign__user=user)


def get_banners_for_ad(user, ad_pk: int):
    return Banner.objects.filter(ad_id=ad_pk, ad__campaign__user=user).order_by("id")


def get_banner_for_ad(user, ad_pk: int, banner_pk: int):
    return get_object_or_404(
        Banner,
        pk=banner_pk,
        ad_id=ad_pk,
        ad__campaign__user=user,
    )


def create_banner_for_ad(ad: Ad, validated_data: dict):
    # TODO: (ERR-6) Аналогично — objects.create() не вызывает full_clean()
    return Banner.objects.create(ad=ad, **validated_data)


def update_banner(banner: Banner, validated_data: dict):
    for field, value in validated_data.items():
        setattr(banner, field, value)
    banner.save()  # TODO: (ERR-7) save() без update_fields и без full_clean() — то же что и ERR-3
    return banner


def delete_banner(banner: Banner):
    banner.delete()
