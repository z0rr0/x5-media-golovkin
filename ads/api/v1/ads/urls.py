from django.urls import path

from .views import AdDetailAPIView, AdListCreateAPIView

urlpatterns = [
    path("", AdListCreateAPIView.as_view(), name="api_ad_list"),
    path("<int:pk>/", AdDetailAPIView.as_view(), name="api_ad_detail"),
]
