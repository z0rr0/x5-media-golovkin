from django.urls import reverse
from django.views.generic import CreateView, ListView, UpdateView

from ads.forms import BannerForm
from ads.models import Banner
from ads.use_cases.banners import get_ad_for_banners
from ads.views.common import ProtectedPermissionView


class BannerListView(ProtectedPermissionView, ListView):
    model = Banner
    paginate_by = 20
    permission_required = "ads.view_banner"
    template_name = "ads/banner_list.html"

    def dispatch(self, request, *args, **kwargs):
        # TODO: (DJANGO-3) Та же проблема с dispatch что и в AdCreateView (DJANGO-2) — запрос к БД до проверки аутентификации
        self.ad = get_ad_for_banners(request.user, kwargs["ad_pk"])
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return Banner.objects.filter(ad=self.ad).order_by("id")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["ad"] = self.ad
        return context


class BannerCreateView(ProtectedPermissionView, CreateView):
    model = Banner
    form_class = BannerForm
    permission_required = "ads.add_banner"
    template_name = "ads/banner_form.html"

    def dispatch(self, request, *args, **kwargs):
        # TODO: (DJANGO-4) Та же проблема с dispatch что и DJANGO-2
        self.ad = get_ad_for_banners(request.user, kwargs["ad_pk"])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.ad = self.ad
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["ad"] = self.ad
        return context

    def get_success_url(self):
        return reverse("banner_list", kwargs={"ad_pk": self.ad.pk})


class BannerUpdateView(ProtectedPermissionView, UpdateView):
    model = Banner
    form_class = BannerForm
    permission_required = "ads.change_banner"
    template_name = "ads/banner_form.html"

    def get_queryset(self):
        return Banner.objects.filter(ad__campaign__user=self.request.user)

    def get_success_url(self):
        return reverse("banner_list", kwargs={"ad_pk": self.object.ad_id})
