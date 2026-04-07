from django.contrib import admin
from .models import ClickLocation

# Register your models here.

@admin.register(ClickLocation)
class ClickLocationAdmin(admin.ModelAdmin):
    list_display = ('id', 'coordinates', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('id',)
    readonly_fields = ('created_at',)
    
    def coordinates(self, obj):
        if obj.point:
            return f"({obj.point[1]:.6f}, {obj.point[0]:.6f})"
        return "No coordinates"
    coordinates.short_description = 'Coordinates'  # Заголовок столбца
