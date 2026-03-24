from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone

from .models import Alert, GeoFence, AnomalyLog
from .serializers import AlertSerializer, AlertDetailSerializer, GeoFenceSerializer, AnomalyLogSerializer


class GeoFenceViewSet(viewsets.ModelViewSet):
    """ViewSet for Geo-Fence operations"""
    queryset = GeoFence.objects.all()
    serializer_class = GeoFenceSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['alert_type', 'severity', 'is_active']
    search_fields = ['name', 'description']
    
    def get_queryset(self):
        return GeoFence.objects.filter(is_active=True)


class AlertViewSet(viewsets.ModelViewSet):
    """ViewSet for Alert operations"""
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vessel', 'alert_type', 'severity', 'status']
    search_fields = ['title', 'vessel__name', 'vessel__mmsi']
    ordering_fields = ['created_at', 'severity']
    ordering = ['-created_at']
    
    def get_queryset(self):
        queryset = Alert.objects.all().select_related('vessel', 'geo_fence')
        
        # Filter by severity
        severity = self.request.query_params.get('severity')
        if severity:
            queryset = queryset.filter(severity=severity)
        
        # Filter by alert type
        alert_type = self.request.query_params.get('alert_type')
        if alert_type:
            queryset = queryset.filter(alert_type=alert_type)
        
        return queryset
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return AlertDetailSerializer
        return AlertSerializer
    
    @action(detail=True, methods=['post'])
    def acknowledge(self, request, pk=None):
        """Acknowledge an alert"""
        alert = self.get_object()
        alert.status = 'acknowledged'
        alert.acknowledged_by = request.user
        alert.acknowledged_at = timezone.now()
        alert.save()
        
        return Response(AlertSerializer(alert).data)
    
    @action(detail=True, methods=['post'])
    def resolve(self, request, pk=None):
        """Resolve an alert"""
        alert = self.get_object()
        alert.status = 'resolved'
        alert.acknowledged_by = request.user
        alert.acknowledged_at = timezone.now()
        alert.save()
        
        return Response(AlertSerializer(alert).data)
    
    @action(detail=False, methods=['get'])
    def active_alerts(self, request):
        """Get all active alerts"""
        alerts = self.get_queryset().filter(status='active')
        serializer = self.get_serializer(alerts, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def critical_alerts(self, request):
        """Get critical alerts"""
        alerts = self.get_queryset().filter(severity='critical', status__in=['active', 'acknowledged'])
        serializer = self.get_serializer(alerts, many=True)
        return Response(serializer.data)


class AnomalyLogViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for viewing Anomaly Logs (read-only)"""
    queryset = AnomalyLog.objects.all().select_related('vessel')
    serializer_class = AnomalyLogSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['vessel', 'anomaly_type']
    ordering = ['-created_at']
    
    @action(detail=False, methods=['get'])
    def by_vessel(self, request):
        """Get anomalies for a specific vessel"""
        vessel_id = request.query_params.get('vessel_id')
        if not vessel_id:
            return Response({'error': 'vessel_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        anomalies = self.get_queryset().filter(vessel_id=vessel_id)
        serializer = self.get_serializer(anomalies, many=True)
        return Response(serializer.data)

