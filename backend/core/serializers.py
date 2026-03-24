from rest_framework import serializers
from .models import ChatMessage, APILog


class ChatMessageSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = ChatMessage
        fields = ['id', 'username', 'message', 'response', 'message_type', 'created_at', 'updated_at']
        read_only_fields = ['response', 'created_at', 'updated_at']


class APILogSerializer(serializers.ModelSerializer):
    class Meta:
        model = APILog
        fields = ['id', 'api_name', 'endpoint', 'method', 'status_code', 'response_time', 'created_at']

