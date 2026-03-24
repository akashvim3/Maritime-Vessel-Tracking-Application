from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from datetime import timedelta
from django.utils import timezone

from .models import Vessel, VesselRoute, VesselStats
from .serializers import (
    VesselListSerializer, VesselDetailSerializer,
    VesselCreateUpdateSerializer, VesselRouteSerializer
)


class VesselViewSet(viewsets.ModelViewSet):
    """ViewSet for Vessel operations"""
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['vessel_type', 'flag', 'status', 'is_active']
    search_fields = ['name', 'mmsi', 'imo', 'call_sign']
    ordering_fields = ['name', 'speed', 'updated_at']
    ordering = ['-updated_at']
    
    def get_queryset(self):
        queryset = Vessel.objects.all().select_related('stats')
        
        # Filter by active status
        is_active = self.request.query_params.get('is_active')
        if is_active:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        # Filter by location bounds (bounding box)
        lat_min = self.request.query_params.get('lat_min')
        lat_max = self.request.query_params.get('lat_max')
        lng_min = self.request.query_params.get('lng_min')
        lng_max = self.request.query_params.get('lng_max')
        
        if all([lat_min, lat_max, lng_min, lng_max]):
            queryset = queryset.filter(
                latitude__gte=float(lat_min),
                latitude__lte=float(lat_max),
                longitude__gte=float(lng_min),
                longitude__lte=float(lng_max)
            )
        
        return queryset
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return VesselDetailSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return VesselCreateUpdateSerializer
        return VesselListSerializer
    
    @action(detail=True, methods=['get'])
    def route_history(self, request, pk=None):
        """Get route history for a vessel"""
        vessel = self.get_object()
        
        # Get last 24 hours or specified time period
        hours = request.query_params.get('hours', '24')
        time_delta = timedelta(hours=int(hours))
        start_time = timezone.now() - time_delta
        
        routes = VesselRoute.objects.filter(
            vessel=vessel,
            timestamp__gte=start_time
        ).order_by('timestamp')
        
        serializer = VesselRouteSerializer(routes, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def active_vessels(self, request):
        """Get all active vessels"""
        vessels = Vessel.objects.filter(is_active=True)
        serializer = self.get_serializer(vessels, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def search_by_location(self, request):
        """Search vessels by location radius"""
        lat = request.query_params.get('lat')
        lng = request.query_params.get('lng')
        radius_nm = request.query_params.get('radius', 10)  # nautical miles
        
        if not lat or not lng:
            return Response(
                {'error': 'lat and lng parameters required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Simple distance calculation (in real app, use PostGIS)
        lat, lng = float(lat), float(lng)
        radius_degrees = float(radius_nm) / 60  # rough conversion
        
        vessels = Vessel.objects.filter(
            latitude__gte=lat - radius_degrees,
            latitude__lte=lat + radius_degrees,
            longitude__gte=lng - radius_degrees,
            longitude__lte=lng + radius_degrees,
            is_active=True
        )
        
        serializer = self.get_serializer(vessels, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def update_position(self, request, pk=None):
        """Update vessel position"""
        vessel = self.get_object()
        
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Authentication required'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        serializer = VesselCreateUpdateSerializer(
            vessel,
            data=request.data,
            partial=True
        )
        
        if serializer.is_valid():
            # Update position timestamp
            serializer.save(last_position_update=timezone.now())
            
            # Create route entry
            if vessel.latitude and vessel.longitude:
                VesselRoute.objects.create(
                    vessel=vessel,
                    latitude=vessel.latitude,
                    longitude=vessel.longitude,
                    speed=vessel.speed,
                    course=vessel.course,
                    heading=vessel.heading,
                    timestamp=timezone.now()
                )
            
            return Response(VesselDetailSerializer(vessel).data)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

