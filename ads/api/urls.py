from django.urls import include, path

urlpatterns = [
    path("v1/", include("ads.api.v1.urls")),
]
