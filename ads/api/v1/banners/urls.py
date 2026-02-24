from django.urls import path

from .views import BannerDetailAPIView, BannerListCreateAPIView

urlpatterns = [
    path("", BannerListCreateAPIView.as_view(), name="api_banner_list"),
    path("<int:pk>/", BannerDetailAPIView.as_view(), name="api_banner_detail"),
]
