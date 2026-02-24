from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from ads.api.v1.common import BaseListAPIView, BaseProtectedAPIView
from ads.models import Banner
from ads.serializers import BannerSerializer
from ads.use_cases.banners import (
    create_banner_for_ad,
    delete_banner,
    get_ad_for_banners,
    get_banner_for_ad,
    get_banners_for_ad,
    update_banner,
)


class BannerListCreateAPIView(BaseListAPIView):
    """CRUD-список баннеров объявления пользователя: list + create."""

    queryset = Banner.objects.all()
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get(self, request, ad_pk):
        # Список ограничен объявлением из URL и текущим пользователем.
        banners = get_banners_for_ad(request.user, ad_pk)
        return self.paginated_response(banners, BannerSerializer)

    def post(self, request, ad_pk):
        # Создание баннера разрешено только внутри своего объявления.
        ad = get_ad_for_banners(request.user, ad_pk)
        serializer = BannerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        banner = create_banner_for_ad(ad, serializer.validated_data)
        out = BannerSerializer(banner)
        return Response(out.data, status=status.HTTP_201_CREATED)


class BannerDetailAPIView(BaseProtectedAPIView):
    """CRUD-деталь баннера внутри объявления пользователя."""

    queryset = Banner.objects.all()
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get(self, request, ad_pk, pk):
        banner = get_banner_for_ad(request.user, ad_pk, pk)
        serializer = BannerSerializer(banner)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, ad_pk, pk):
        banner = get_banner_for_ad(request.user, ad_pk, pk)
        serializer = BannerSerializer(banner, data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = update_banner(banner, serializer.validated_data)
        out = BannerSerializer(updated)
        return Response(out.data, status=status.HTTP_200_OK)

    def patch(self, request, ad_pk, pk):
        banner = get_banner_for_ad(request.user, ad_pk, pk)
        serializer = BannerSerializer(banner, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated = update_banner(banner, serializer.validated_data)
        out = BannerSerializer(updated)
        return Response(out.data, status=status.HTTP_200_OK)

    def delete(self, request, ad_pk, pk):
        banner = get_banner_for_ad(request.user, ad_pk, pk)
        delete_banner(banner)
        return Response(status=status.HTTP_204_NO_CONTENT)
