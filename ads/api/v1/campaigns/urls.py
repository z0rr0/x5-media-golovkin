from django.urls import path

from .views import CampaignDetailAPIView, CampaignListCreateAPIView

urlpatterns = [
    path("", CampaignListCreateAPIView.as_view(), name="api_campaign_list"),
    path("<int:pk>/", CampaignDetailAPIView.as_view(), name="api_campaign_detail"),
]
