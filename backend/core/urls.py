from django.urls import path
from .views import ChatMessageListView, ChatMessageCreateView, APILogListView, HealthCheckView

app_name = 'core'

urlpatterns = [
    path('health/', HealthCheckView.as_view(), name='health-check'),
    path('chat/', ChatMessageListView.as_view(), name='chat-list'),
    path('chat/create/', ChatMessageCreateView.as_view(), name='chat-create'),
    path('logs/', APILogListView.as_view(), name='api-logs'),
]

