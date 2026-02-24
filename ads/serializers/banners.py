from rest_framework import serializers

from ads.models import Banner


class BannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Banner
        fields = [
            "id",
            "ad",
            "external_id",
            "width",
            "height",
            "file",
            "status",
            "created_at",
        ]
        read_only_fields = ["id", "ad", "created_at"]
