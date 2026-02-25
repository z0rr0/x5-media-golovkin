from django.contrib.auth import views as auth_views
from django.urls import path
from .views import (
    AdCreateView,
    AdDeleteView,
    AdUpdateView,
    BannerCreateView,
    BannerListView,
    BannerUpdateView,
    CampaignCreateView,
    CampaignDeleteView,
    CampaignDetailView,
    CampaignListView,
    CampaignUpdateView,
)

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='ads/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('', CampaignListView.as_view(), name='campaign_list'),
    path('campaigns/add/', CampaignCreateView.as_view(), name='campaign_add'),
    path('campaigns/<int:pk>/', CampaignDetailView.as_view(), name='campaign_detail'),
    path('campaigns/<int:pk>/edit/', CampaignUpdateView.as_view(), name='campaign_edit'),
    path('campaigns/<int:pk>/delete/', CampaignDeleteView.as_view(), name='campaign_delete'),

    path('campaigns/<int:campaign_pk>/ads/add/', AdCreateView.as_view(), name='ad_add'),
    path('campaigns/<int:campaign_pk>/ads/<int:pk>/edit/', AdUpdateView.as_view(), name='ad_edit'),
    path('campaigns/<int:campaign_pk>/ads/<int:pk>/delete/', AdDeleteView.as_view(), name='ad_delete'),

    path('ads/<int:ad_pk>/banners/', BannerListView.as_view(), name='banner_list'),
    path('ads/<int:ad_pk>/banners/add/', BannerCreateView.as_view(), name='banner_add'),
    path('ads/<int:ad_pk>/banners/<int:pk>/edit/', BannerUpdateView.as_view(), name='banner_edit'),
    # TODO: (LOGIC-3) Нет маршрута для удаления баннера (BannerDeleteView) — это ОК
]
