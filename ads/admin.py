from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import Ad, Banner, Campaign, User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    fieldsets = DjangoUserAdmin.fieldsets + (
        ('Additional info', {'fields': ('position', 'phone')}),
    )
    add_fieldsets = DjangoUserAdmin.add_fieldsets + (
        ('Additional info', {'fields': ('position', 'phone')}),
    )
    list_display = ('username', 'email', 'first_name', 'last_name', 'position', 'is_staff', 'is_active')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'position')


@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'user', 'start_date', 'end_date', 'budget', 'strategy')
    list_filter = ('strategy',)
    search_fields = ('name', 'user__username')


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'campaign', 'placement', 'url')
    list_filter = ('placement',)
    search_fields = ('name', 'campaign__name')


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('id', 'external_id', 'ad', 'width', 'height', 'status')
    list_filter = ('status',)
    search_fields = ('external_id', 'ad__name')
