from django.contrib import admin
from .models import PublicReport, Project, Feedback, ActivityLog, PerformanceMetric


@admin.register(PublicReport)
class PublicReportAdmin(admin.ModelAdmin):
    list_display = ['title', 'report_type', 'publication_date', 'is_published', 'language', 'download_count']
    list_filter = ['report_type', 'is_published', 'language', 'publication_date']
    search_fields = ['title', 'description']
    readonly_fields = ['file_size', 'download_count', 'created_at', 'updated_at']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'status', 'budget', 'spent_amount', 'progress_percentage', 'start_date', 'end_date']
    list_filter = ['status', 'department', 'is_public']
    search_fields = ['name', 'description', 'responsible']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['name', 'feedback_type', 'status', 'language', 'is_public', 'created_at']
    list_filter = ['feedback_type', 'status', 'language', 'is_public']
    search_fields = ['name', 'email', 'message']
    readonly_fields = ['responded_at', 'created_at', 'updated_at']


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ['action_type', 'entity_type', 'performed_by', 'timestamp']
    list_filter = ['action_type', 'entity_type', 'timestamp']
    search_fields = ['description']
    readonly_fields = ['timestamp']
    
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser


@admin.register(PerformanceMetric)
class PerformanceMetricAdmin(admin.ModelAdmin):
    list_display = ['name', 'metric_type', 'value', 'target', 'unit', 'measurement_date']
    list_filter = ['metric_type', 'measurement_date']
    search_fields = ['name']
    readonly_fields = ['created_at']
