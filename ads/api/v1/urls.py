from django.urls import include, path

urlpatterns = [
    path("campaigns/", include("ads.api.v1.campaigns.urls")),
    path("campaigns/<int:campaign_pk>/ads/", include("ads.api.v1.ads.urls")),
    path("ads/<int:ad_pk>/banners/", include("ads.api.v1.banners.urls")),
]
