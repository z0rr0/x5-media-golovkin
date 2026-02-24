from rest_framework import status
from rest_framework.response import Response

from ads.models import Ad
from ads.serializers import AdSerializer
from ads.use_cases.ads import (
    create_ad_for_campaign,
    delete_ad,
    get_ad_for_campaign,
    get_ads_for_campaign,
    get_campaign_for_ads,
    update_ad,
)

from ads.api.v1.common import BaseListAPIView, BaseProtectedAPIView


class AdListCreateAPIView(BaseListAPIView):
    """CRUD-список объявлений внутри кампании пользователя: list + create."""

    queryset = Ad.objects.all()

    def get(self, request, campaign_pk):
        # Список ограничен кампанией из URL и текущим пользователем.
        ads = get_ads_for_campaign(request.user, campaign_pk)
        return self.paginated_response(ads, AdSerializer)

    def post(self, request, campaign_pk):
        # Нельзя создать объявление в чужой кампании.
        campaign = get_campaign_for_ads(request.user, campaign_pk)
        serializer = AdSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        ad = create_ad_for_campaign(campaign, serializer.validated_data)
        out = AdSerializer(ad)
        return Response(out.data, status=status.HTTP_201_CREATED)


class AdDetailAPIView(BaseProtectedAPIView):
    """CRUD-деталь объявления внутри кампании пользователя."""

    queryset = Ad.objects.all()

    def get(self, request, campaign_pk, pk):
        ad = get_ad_for_campaign(request.user, campaign_pk, pk)
        serializer = AdSerializer(ad)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, campaign_pk, pk):
        ad = get_ad_for_campaign(request.user, campaign_pk, pk)
        serializer = AdSerializer(ad, data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = update_ad(ad, serializer.validated_data)
        out = AdSerializer(updated)
        return Response(out.data, status=status.HTTP_200_OK)

    def patch(self, request, campaign_pk, pk):
        ad = get_ad_for_campaign(request.user, campaign_pk, pk)
        serializer = AdSerializer(ad, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated = update_ad(ad, serializer.validated_data)
        out = AdSerializer(updated)
        return Response(out.data, status=status.HTTP_200_OK)

    def delete(self, request, campaign_pk, pk):
        ad = get_ad_for_campaign(request.user, campaign_pk, pk)
        delete_ad(ad)
        return Response(status=status.HTTP_204_NO_CONTENT)
