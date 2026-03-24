from rest_framework import serializers
from .models import Alert, GeoFence, AnomalyLog


class GeoFenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeoFence
        fields = ['id', 'name', 'description', 'center_latitude', 'center_longitude', 'radius_nm', 'alert_type', 'severity', 'is_active']


class AlertSerializer(serializers.ModelSerializer):
    vessel_name = serializers.CharField(source='vessel.name', read_only=True)
    geo_fence_name = serializers.CharField(source='geo_fence.name', read_only=True)
    
    class Meta:
        model = Alert
        fields = [
            'id', 'vessel', 'vessel_name', 'geo_fence', 'geo_fence_name',
            'alert_type', 'severity', 'title', 'description',
            'latitude', 'longitude', 'status', 'acknowledged_by', 'acknowledged_at',
            'metadata', 'created_at', 'updated_at'
        ]


class AlertDetailSerializer(serializers.ModelSerializer):
    vessel_details = serializers.SerializerMethodField()
    
    class Meta:
        model = Alert
        fields = '__all__'
    
    def get_vessel_details(self, obj):
        return {
            'id': obj.vessel.id,
            'name': obj.vessel.name,
            'mmsi': obj.vessel.mmsi,
            'type': obj.vessel.vessel_type,
        }


class AnomalyLogSerializer(serializers.ModelSerializer):
    vessel_name = serializers.CharField(source='vessel.name', read_only=True)
    
    class Meta:
        model = AnomalyLog
        fields = ['id', 'vessel', 'vessel_name', 'anomaly_type', 'confidence_score', 'description', 'created_at']

