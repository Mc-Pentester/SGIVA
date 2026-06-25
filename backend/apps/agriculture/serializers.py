from rest_framework import serializers
from .models import Campaign, Zone, Activity, YieldData, ProductionIndicator


class CampaignSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campaign
        fields = ['id', 'name', 'description', 'start_date', 'end_date', 
                  'status', 'budget', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class ZoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Zone
        fields = ['id', 'name', 'description', 'area_hectares', 'geometry', 
                  'soil_type', 'irrigation_type', 'created_at']
        read_only_fields = ['id', 'created_at']


class ActivitySerializer(serializers.ModelSerializer):
    campaign_name = serializers.CharField(source='campaign.name', read_only=True)
    zone_name = serializers.CharField(source='zone.name', read_only=True)
    assigned_to_name = serializers.CharField(source='assigned_to.get_full_name', read_only=True)
    
    class Meta:
        model = Activity
        fields = ['id', 'campaign', 'campaign_name', 'zone', 'zone_name', 
                  'activity_type', 'description', 'scheduled_date', 'completed_date', 
                  'status', 'assigned_to', 'assigned_to_name', 'notes', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class YieldDataSerializer(serializers.ModelSerializer):
    activity_type = serializers.CharField(source='activity.activity_type', read_only=True)
    
    class Meta:
        model = YieldData
        fields = ['id', 'activity', 'activity_type', 'crop_type', 'quantity_tons', 
                  'quality_grade', 'harvest_date', 'notes', 'created_at']
        read_only_fields = ['id', 'created_at']


class ProductionIndicatorSerializer(serializers.ModelSerializer):
    campaign_name = serializers.CharField(source='campaign.name', read_only=True)
    achievement_percentage = serializers.ReadOnlyField()
    
    class Meta:
        model = ProductionIndicator
        fields = ['id', 'campaign', 'campaign_name', 'indicator_name', 
                  'target_value', 'actual_value', 'unit', 'measurement_date', 
                  'notes', 'achievement_percentage', 'created_at']
        read_only_fields = ['id', 'created_at']
