from rest_framework import serializers
from .models import Vessel, VesselRoute, VesselStats


class VesselRouteSerializer(serializers.ModelSerializer):
    class Meta:
        model = VesselRoute
        fields = ['id', 'latitude', 'longitude', 'speed', 'course', 'heading', 'timestamp']


class VesselStatsSerializer(serializers.ModelSerializer):
    class Meta:
        model = VesselStats
        fields = ['total_distance_traveled', 'avg_speed', 'max_speed', 'total_voyages', 'last_port', 'last_port_departure']


class VesselListSerializer(serializers.ModelSerializer):
    stats = VesselStatsSerializer(read_only=True)
    coordinates = serializers.SerializerMethodField()
    
    class Meta:
        model = Vessel
        fields = [
            'id', 'name', 'mmsi', 'imo', 'vessel_type', 'flag', 'owner',
            'latitude', 'longitude', 'coordinates', 'speed', 'course', 'heading',
            'destination', 'eta', 'status', 'last_position_update', 'stats',
            'created_at', 'updated_at'
        ]
    
    def get_coordinates(self, obj):
        if obj.latitude and obj.longitude:
            return {'lat': obj.latitude, 'lng': obj.longitude}
        return None


class VesselDetailSerializer(serializers.ModelSerializer):
    stats = VesselStatsSerializer(read_only=True)
    routes = VesselRouteSerializer(many=True, read_only=True)
    coordinates = serializers.SerializerMethodField()
    
    class Meta:
        model = Vessel
        fields = [
            'id', 'name', 'mmsi', 'imo', 'call_sign', 'vessel_type', 'flag', 'owner',
            'length', 'width', 'draft', 'gross_tonnage', 'deadweight_tonnage',
            'latitude', 'longitude', 'coordinates', 'position',
            'speed', 'course', 'heading', 'destination', 'eta', 'status',
            'is_active', 'last_position_update', 'data_source',
            'stats', 'routes', 'created_at', 'updated_at'
        ]
    
    def get_coordinates(self, obj):
        if obj.latitude and obj.longitude:
            return {'lat': obj.latitude, 'lng': obj.longitude}
        return None


class VesselCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vessel
        fields = [
            'name', 'mmsi', 'imo', 'call_sign', 'vessel_type', 'flag', 'owner',
            'length', 'width', 'draft', 'gross_tonnage', 'deadweight_tonnage',
            'latitude', 'longitude', 'speed', 'course', 'heading',
            'destination', 'eta', 'status'
        ]

