from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from ads.forms import CampaignForm
from ads.models import Ad, Campaign
from ads.use_cases.campaigns import get_campaigns_for_user
from ads.utils import ad_banner_stats, campaign_banner_stats
from ads.views.common import ProtectedPermissionView


class CampaignListView(ProtectedPermissionView, ListView):
    model = Campaign
    paginate_by = 20
    permission_required = "ads.view_campaign"
    template_name = "ads/campaign_list.html"

    def get_queryset(self):
        return get_campaigns_for_user(self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        campaigns = list(context["object_list"])
        stats = campaign_banner_stats([c.id for c in campaigns]) if campaigns else {}
        for campaign in campaigns:
            stat = stats.get(campaign.id, {"count": 0, "formats": set()})  # TODO: плохо, что в 2 местах нужно помнить этот формат
            campaign.banner_count = stat["count"]
            campaign.banner_formats = sorted(stat["formats"])
        context["object_list"] = campaigns
        return context


class CampaignCreateView(ProtectedPermissionView, CreateView):
    model = Campaign
    form_class = CampaignForm
    permission_required = "ads.add_campaign"
    template_name = "ads/campaign_form.html"

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("campaign_list")


class CampaignUpdateView(ProtectedPermissionView, UpdateView):
    model = Campaign
    form_class = CampaignForm
    permission_required = "ads.change_campaign"
    template_name = "ads/campaign_form.html"

    def get_queryset(self):
        return get_campaigns_for_user(self.request.user)

    def get_success_url(self):
        return reverse("campaign_list")


class CampaignDeleteView(ProtectedPermissionView, DeleteView):
    model = Campaign
    permission_required = "ads.delete_campaign"
    template_name = "ads/confirm_delete.html"
    success_url = reverse_lazy("campaign_list")

    def get_queryset(self):
        return get_campaigns_for_user(self.request.user)


class CampaignDetailView(ProtectedPermissionView, DetailView):
    model = Campaign
    permission_required = ("ads.view_campaign", "ads.view_ad", "ads.view_banner")
    template_name = "ads/campaign_detail.html"

    def get_queryset(self):
        return get_campaigns_for_user(self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        ads = list(Ad.objects.filter(campaign=self.object).order_by("id"))  # TODO: (PERF-2) Нет пагинации для объявлений — если в кампании 10000 объявлений, все загрузятся в память за один запрос
        stats = ad_banner_stats([ad.id for ad in ads]) if ads else {}
        for ad in ads:
            stat = stats.get(ad.id, {"count": 0, "formats": set()})
            ad.banner_count = stat["count"]
            ad.banner_formats = sorted(stat["formats"])
        context["ads"] = ads
        return context
