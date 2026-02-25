from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.settings import api_settings
from rest_framework.views import APIView


class BaseProtectedAPIView(APIView):
    """Общий базовый API-класс: только авторизованный доступ + model permissions."""

    permission_classes = [permissions.IsAuthenticated, permissions.DjangoModelPermissions]
    # TODO: (SEC-9) DjangoModelPermissions требует атрибут queryset на view для определения модели. Здесь queryset задаётся в дочерних классах, но если забыть — permissions пропустят всё. Нет throttling — API уязвим к brute-force и DoS


class BaseListAPIView(BaseProtectedAPIView):
    """База для list-endpoint с пагинацией из DRF settings."""

    def paginated_response(self, queryset, serializer_class):
        paginator_class = api_settings.DEFAULT_PAGINATION_CLASS
        if paginator_class is None:
            serializer = serializer_class(queryset, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        paginator = paginator_class()
        page = paginator.paginate_queryset(queryset, self.request, view=self)
        serializer = serializer_class(page, many=True)
        return paginator.get_paginated_response(serializer.data)
