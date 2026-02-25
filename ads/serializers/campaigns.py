from rest_framework import serializers

from ads.models import Campaign


class CampaignSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campaign
        fields = [
            "id",
            "name",
            "user",
            "start_date",
            "end_date",
            "budget",
            "strategy",
            "max_impressions_per_day",
            "targeting",  # TODO: (SEC-10) JSONField targeting принимает произвольный JSON без валидации структуры — можно записать огромный JSON и забить БД, или сохранить невалидные данные таргетинга
            "created_at",
        ]
        read_only_fields = ["id", "user", "created_at"]

    def validate(self, attrs):
        # TODO: (DJANGO-5) Валидация дублирует логику из Campaign.clean() — нарушение DRY. При изменении правил нужно обновлять два места. Лучше вызывать model.full_clean() в одном месте
        start_date = attrs.get("start_date", getattr(self.instance, "start_date", None))
        end_date = attrs.get("end_date", getattr(self.instance, "end_date", None))
        if start_date and end_date and end_date < start_date:
            raise serializers.ValidationError({"end_date": "End date cannot be earlier than start date."})

        strategy = attrs.get("strategy", getattr(self.instance, "strategy", None))
        max_impressions = attrs.get(
            "max_impressions_per_day",
            getattr(self.instance, "max_impressions_per_day", None),
        )
        if strategy == Campaign.Strategy.MAX_IMPRESSIONS:
            if max_impressions is None:
                raise serializers.ValidationError(
                    {"max_impressions_per_day": "Required for maximum impressions strategy."}
                )
        else:
            if max_impressions is not None:
                raise serializers.ValidationError(
                    {"max_impressions_per_day": "Must be empty for even budget strategy."}
                )
        return attrs
