from django.contrib import admin
from .models import Campaign, Zone, Activity, YieldData, ProductionIndicator


@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ['name', 'start_date', 'end_date', 'status', 'budget']
    list_filter = ['status', 'start_date', 'end_date']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Zone)
class ZoneAdmin(admin.ModelAdmin):
    list_display = ['name', 'area_hectares', 'soil_type', 'irrigation_type']
    list_filter = ['soil_type', 'irrigation_type']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at']


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ['campaign', 'activity_type', 'zone', 'scheduled_date', 'status', 'assigned_to']
    list_filter = ['activity_type', 'status', 'scheduled_date']
    search_fields = ['description', 'campaign__name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(YieldData)
class YieldDataAdmin(admin.ModelAdmin):
    list_display = ['activity', 'crop_type', 'quantity_tons', 'quality_grade', 'harvest_date']
    list_filter = ['crop_type', 'harvest_date']
    search_fields = ['crop_type', 'activity__description']
    readonly_fields = ['created_at']


@admin.register(ProductionIndicator)
class ProductionIndicatorAdmin(admin.ModelAdmin):
    list_display = ['campaign', 'indicator_name', 'target_value', 'actual_value', 'unit', 'measurement_date']
    list_filter = ['campaign', 'measurement_date']
    search_fields = ['indicator_name', 'campaign__name']
    readonly_fields = ['created_at']
