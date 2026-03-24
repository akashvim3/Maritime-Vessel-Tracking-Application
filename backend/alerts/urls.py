from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AlertViewSet, GeoFenceViewSet, AnomalyLogViewSet

router = DefaultRouter()
router.register(r'alerts', AlertViewSet, basename='alert')
router.register(r'geo-fences', GeoFenceViewSet, basename='geo-fence')
router.register(r'anomalies', AnomalyLogViewSet, basename='anomaly')

app_name = 'alerts'

urlpatterns = [
    path('', include(router.urls)),
]

