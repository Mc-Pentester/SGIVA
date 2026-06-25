from django.contrib import admin
from .models import InfrastructureType, Infrastructure, MaintenanceRecord, Alert, TechnicianReport


@admin.register(InfrastructureType)
class InfrastructureTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at']


@admin.register(Infrastructure)
class InfrastructureAdmin(admin.ModelAdmin):
    list_display = ['name', 'infrastructure_type', 'status', 'priority', 'construction_date']
    list_filter = ['infrastructure_type', 'status', 'priority']
    search_fields = ['name', 'description', 'address']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(MaintenanceRecord)
class MaintenanceRecordAdmin(admin.ModelAdmin):
    list_display = ['infrastructure', 'maintenance_type', 'scheduled_date', 'status', 'cost']
    list_filter = ['maintenance_type', 'status', 'scheduled_date']
    search_fields = ['infrastructure__name', 'description']
    readonly_fields = ['created_at']


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ['infrastructure', 'alert_type', 'status', 'priority', 'created_at']
    list_filter = ['alert_type', 'status', 'priority']
    search_fields = ['infrastructure__name', 'description', 'reported_by_citizen']
    readonly_fields = ['created_at', 'resolved_at']


@admin.register(TechnicianReport)
class TechnicianReportAdmin(admin.ModelAdmin):
    list_display = ['infrastructure', 'technician', 'report_date', 'urgency_level']
    list_filter = ['urgency_level', 'report_date']
    search_fields = ['infrastructure__name', 'technician__email']
    readonly_fields = ['created_at']
