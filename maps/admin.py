from django.contrib import admin
from .models import MapStyle


@admin.register(MapStyle)
class MapStyleAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_default', 'created_at')
    list_filter = ('is_default', 'created_at')


