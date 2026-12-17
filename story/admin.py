from django.contrib import admin

from core.admin.url_fields import ASSUME_HTTPS
from story.models import Story


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    formfield_overrides = ASSUME_HTTPS
    list_display = ("name", "is_story", "created")
    search_fields = ("name", "content")
    list_filter = ("is_story",)
