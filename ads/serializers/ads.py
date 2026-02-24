from rest_framework import serializers

from ads.models import Ad


class AdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ad
        fields = [
            "id",
            "name",
            "campaign",
            "placement",
            "url",
            "text",
            "created_at",
        ]
        read_only_fields = ["id", "campaign", "created_at"]
