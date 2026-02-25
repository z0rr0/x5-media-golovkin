from django import forms

from .models import Ad, Banner, Campaign


class CampaignForm(forms.ModelForm):
    # TODO: (DJANGO-6) Поле targeting (JSONField) отображается как простой textarea — пользователь должен вводить JSON вручную, нет клиентской валидации формата и нет виджета
    class Meta:
        model = Campaign
        fields = [
            'name',
            'start_date',
            'end_date',
            'budget',
            'strategy',
            'max_impressions_per_day',
            'targeting',
        ]
        # TODO: (DJANGO-7) Нет widgets — поля дат отображаются как обычный текстовый input вместо DateInput. Нет help_text/labels для UX


class AdForm(forms.ModelForm):
    class Meta:
        model = Ad
        fields = ['name', 'placement', 'url', 'text']


class BannerForm(forms.ModelForm):
    class Meta:
        model = Banner
        fields = ['external_id', 'width', 'height', 'file', 'status']
