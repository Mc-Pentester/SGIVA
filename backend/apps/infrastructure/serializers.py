from rest_framework import serializers
from .models import InfrastructureType, Infrastructure, MaintenanceRecord, Alert, TechnicianReport


class InfrastructureTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = InfrastructureType
        fields = ['id', 'name', 'description', 'icon', 'created_at']
        read_only_fields = ['id', 'created_at']


class InfrastructureSerializer(serializers.ModelSerializer):
    type_name = serializers.CharField(source='infrastructure_type.name', read_only=True)
    
    class Meta:
        model = Infrastructure
        fields = ['id', 'name', 'infrastructure_type', 'type_name', 'description', 
                  'latitude', 'longitude', 'address', 'status', 'priority', 
                  'construction_date', 'last_inspection_date', 'responsible_department', 
                  'photo', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class MaintenanceRecordSerializer(serializers.ModelSerializer):
    infrastructure_name = serializers.CharField(source='infrastructure.name', read_only=True)
    performed_by_name = serializers.CharField(source='performed_by.get_full_name', read_only=True)
    
    class Meta:
        model = MaintenanceRecord
        fields = ['id', 'infrastructure', 'infrastructure_name', 'maintenance_type', 
                  'description', 'scheduled_date', 'completed_date', 'status', 
                  'cost', 'performed_by', 'performed_by_name', 'notes', 
                  'before_photo', 'after_photo', 'created_at']
        read_only_fields = ['id', 'created_at']


class AlertSerializer(serializers.ModelSerializer):
    infrastructure_name = serializers.CharField(source='infrastructure.name', read_only=True)
    reported_by_name = serializers.CharField(source='reported_by.get_full_name', read_only=True)
    
    class Meta:
        model = Alert
        fields = ['id', 'infrastructure', 'infrastructure_name', 'alert_type', 
                  'description', 'reported_by', 'reported_by_name', 'reported_by_citizen', 
                  'citizen_contact', 'status', 'priority', 'location_description', 
                  'photo', 'resolved_at', 'resolution_notes', 'created_at']
        read_only_fields = ['id', 'created_at']


class TechnicianReportSerializer(serializers.ModelSerializer):
    infrastructure_name = serializers.CharField(source='infrastructure.name', read_only=True)
    technician_name = serializers.CharField(source='technician.get_full_name', read_only=True)
    
    class Meta:
        model = TechnicianReport
        fields = ['id', 'infrastructure', 'infrastructure_name', 'technician', 
                  'technician_name', 'report_date', 'condition_assessment', 
                  'immediate_actions_taken', 'recommended_actions', 'estimated_repair_cost', 
                  'urgency_level', 'photos', 'created_at']
        read_only_fields = ['id', 'created_at']
