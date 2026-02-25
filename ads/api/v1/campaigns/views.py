from rest_framework import status
from rest_framework.response import Response

from ads.models import Campaign
from ads.serializers import CampaignSerializer
from ads.use_cases.campaigns import (
    create_campaign_for_user,
    delete_campaign,
    get_campaign_for_user,
    get_campaigns_for_user,
    update_campaign,
)

from ads.api.v1.common import BaseListAPIView, BaseProtectedAPIView


class CampaignListCreateAPIView(BaseListAPIView):
    """CRUD-список кампаний текущего пользователя: list + create."""

    queryset = Campaign.objects.all()

    def get(self, request):
        # Показываем только кампании владельца, отсортированные по pk.
        campaigns = get_campaigns_for_user(request.user)
        return self.paginated_response(campaigns, CampaignSerializer)

    def post(self, request):
        # При создании владелец кампании всегда берется из request.user.
        serializer = CampaignSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        campaign = create_campaign_for_user(request.user, serializer.validated_data)  # TODO: (DJANGO-1) Нет транзакции (transaction.atomic) — при ошибке после create данные останутся в БД в невалидном состоянии
        out = CampaignSerializer(campaign)
        return Response(out.data, status=status.HTTP_201_CREATED)


class CampaignDetailAPIView(BaseProtectedAPIView):
    """CRUD-деталь кампании текущего пользователя: retrieve/update/partial_update/delete."""

    queryset = Campaign.objects.all()

    def get(self, request, pk):
        campaign = get_campaign_for_user(request.user, pk)
        serializer = CampaignSerializer(campaign)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        campaign = get_campaign_for_user(request.user, pk)
        serializer = CampaignSerializer(campaign, data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = update_campaign(campaign, serializer.validated_data)
        out = CampaignSerializer(updated)
        return Response(out.data, status=status.HTTP_200_OK)

    def patch(self, request, pk):
        campaign = get_campaign_for_user(request.user, pk)
        serializer = CampaignSerializer(campaign, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated = update_campaign(campaign, serializer.validated_data)
        out = CampaignSerializer(updated)
        return Response(out.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        campaign = get_campaign_for_user(request.user, pk)
        delete_campaign(campaign)
        return Response(status=status.HTTP_204_NO_CONTENT)
