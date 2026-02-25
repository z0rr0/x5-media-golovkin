from django.shortcuts import get_object_or_404

from ads.models import Campaign


def get_campaigns_for_user(user):
    return Campaign.objects.filter(user=user).order_by("id")


def get_campaign_for_user(user, campaign_pk: int):
    return get_object_or_404(Campaign, pk=campaign_pk, user=user)


def create_campaign_for_user(user, validated_data: dict):
    # TODO: (ERR-2) Campaign.objects.create() не вызывает full_clean() — валидация модели (clean()) обходится. Бизнес-правила из Campaign.clean() (проверка дат, стратегии) не применяются при создании через API
    return Campaign.objects.create(user=user, **validated_data)


def update_campaign(campaign: Campaign, validated_data: dict):
    for field, value in validated_data.items():
        setattr(campaign, field, value)
    campaign.save()  # TODO: (ERR-3) save() без full_clean() и без update_fields — сохраняются все поля объекта, нет гарантии атомарности и нет валидации модели. Также возможно race condition при одновременном редактировании
    return campaign


def delete_campaign(campaign: Campaign):
    campaign.delete()
