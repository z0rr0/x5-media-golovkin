from django.urls import reverse
from django.views.generic import CreateView, DeleteView, UpdateView

from ads.forms import AdForm
from ads.models import Ad
from ads.use_cases.campaigns import get_campaign_for_user
from ads.views.common import ProtectedPermissionView


class AdCreateView(ProtectedPermissionView, CreateView):
    model = Ad
    form_class = AdForm
    permission_required = "ads.add_ad"
    template_name = "ads/ad_form.html"

    def dispatch(self, request, *args, **kwargs):
        # TODO: (DJANGO-2) get_campaign_for_user вызывается до проверки permissions (dispatch вызывает check_permissions позже). Если пользователь не аутентифицирован, будет 404 вместо 401/403. Порядок MRO: LoginRequiredMixin должен проверяться первым
        self.campaign = get_campaign_for_user(request.user, kwargs["campaign_pk"])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.campaign = self.campaign
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["campaign"] = self.campaign
        return context

    def get_success_url(self):
        return reverse("campaign_detail", kwargs={"pk": self.campaign.pk})


class AdUpdateView(ProtectedPermissionView, UpdateView):
    model = Ad
    form_class = AdForm
    permission_required = "ads.change_ad"
    template_name = "ads/ad_form.html"

    def get_queryset(self):
        return Ad.objects.filter(campaign__user=self.request.user)

    def get_success_url(self):
        return reverse("campaign_detail", kwargs={"pk": self.object.campaign_id})


class AdDeleteView(ProtectedPermissionView, DeleteView):
    model = Ad
    permission_required = "ads.delete_ad"
    template_name = "ads/confirm_delete.html"

    def get_queryset(self):
        return Ad.objects.filter(campaign__user=self.request.user)

    def get_success_url(self):
        return reverse("campaign_detail", kwargs={"pk": self.object.campaign_id})
