from rest_framework import serializers
from .models import PublicReport, Project, Feedback, ActivityLog, PerformanceMetric


class PublicReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = PublicReport
        fields = ['id', 'title', 'report_type', 'description', 'publication_date', 
                  'file', 'file_size', 'download_count', 'is_published', 'language', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'file_size', 'download_count', 'created_at', 'updated_at']


class ProjectSerializer(serializers.ModelSerializer):
    remaining_budget = serializers.ReadOnlyField()
    
    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'status', 'budget', 'spent_amount', 
                  'remaining_budget', 'start_date', 'end_date', 'responsible', 
                  'department', 'progress_percentage', 'is_public', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class FeedbackSerializer(serializers.ModelSerializer):
    responded_by_name = serializers.CharField(source='responded_by.get_full_name', read_only=True)
    
    class Meta:
        model = Feedback
        fields = ['id', 'feedback_type', 'name', 'email', 'phone', 'message', 
                  'language', 'attachment', 'status', 'response', 'responded_by', 
                  'responded_by_name', 'responded_at', 'is_public', 'created_at', 'updated_at']
        read_only_fields = ['id', 'responded_at', 'created_at', 'updated_at']


class ActivityLogSerializer(serializers.ModelSerializer):
    performed_by_name = serializers.CharField(source='performed_by.get_full_name', read_only=True)
    
    class Meta:
        model = ActivityLog
        fields = ['id', 'action_type', 'description', 'entity_type', 'entity_id', 
                  'performed_by', 'performed_by_name', 'ip_address', 'timestamp']
        read_only_fields = ['id', 'timestamp']


class PerformanceMetricSerializer(serializers.ModelSerializer):
    achievement_percentage = serializers.ReadOnlyField()
    
    class Meta:
        model = PerformanceMetric
        fields = ['id', 'metric_type', 'name', 'value', 'target', 'unit', 
                  'measurement_date', 'notes', 'achievement_percentage', 'created_at']
        read_only_fields = ['id', 'created_at']
