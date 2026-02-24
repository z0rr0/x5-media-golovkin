from django import forms

from .models import Ad, Banner, Campaign


class CampaignForm(forms.ModelForm):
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


class AdForm(forms.ModelForm):
    class Meta:
        model = Ad
        fields = ['name', 'placement', 'url', 'text']


class BannerForm(forms.ModelForm):
    class Meta:
        model = Banner
        fields = ['external_id', 'width', 'height', 'file', 'status']
