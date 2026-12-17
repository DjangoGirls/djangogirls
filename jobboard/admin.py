from django.contrib import admin

from core.admin.url_fields import ASSUME_HTTPS

from .models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    formfield_overrides = ASSUME_HTTPS
    list_display = ("role", "company", "location", "remuneration", "open", "date_created")
    search_fields = ("company", "role")
    list_filter = ("open", "company", "location", "date_created")
