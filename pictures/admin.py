from django.contrib import admin

from core.admin.url_fields import ASSUME_HTTPS

from .models import StockPicture


@admin.register(StockPicture)
class StockPictureAdmin(admin.ModelAdmin):
    formfield_overrides = ASSUME_HTTPS
    list_display = ("photo", "kind")
