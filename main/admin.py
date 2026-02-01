from django.contrib import admin
from .models import HeroSlider


class HeroSliderAdmin(admin.ModelAdmin):
    list_display = ('title', 'published', 'created_at')
    list_filter = ('published',)
    search_fields = ('title',)
    list_editable = ('published',)


admin.site.register(HeroSlider, HeroSliderAdmin)
