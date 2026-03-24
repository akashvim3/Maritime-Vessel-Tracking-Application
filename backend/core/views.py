"""
Views for core app
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from django.db.models import Q
import time
import json
import google.generativeai as genai

from .models import ChatMessage, APILog
from .serializers import ChatMessageSerializer, APILogSerializer
from vessels.models import Vessel
from users.services import GeminiService


class HealthCheckView(APIView):
    """Health check endpoint"""
    permission_classes = []
    
    def get(self, request):
        return Response({
            'status': 'healthy',
            'message': 'Maritime API is running',
            'timestamp': time.time()
        })


class ChatMessageListView(APIView):
    """List chat messages for current user"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        messages = ChatMessage.objects.filter(user=request.user)
        serializer = ChatMessageSerializer(messages, many=True)
        return Response(serializer.data)


class ChatMessageCreateView(APIView):
    """Process chat message and generate response"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        message = request.data.get('message', '')
        if not message:
            return Response(
                {'error': 'Message is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Determine message type and process
            gemini_service = GeminiService()
            response_text = gemini_service.process_message(message, request.user)
            
            # Save chat message
            chat_message = ChatMessage.objects.create(
                user=request.user,
                message=message,
                response=response_text,
                message_type=gemini_service.get_message_type(message)
            )
            
            serializer = ChatMessageSerializer(chat_message)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class APILogListView(APIView):
    """List API logs (admin only)"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        if not request.user.is_staff:
            return Response(
                {'error': 'Permission denied'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        api_name = request.query_params.get('api_name')
        logs = APILog.objects.all()
        
        if api_name:
            logs = logs.filter(api_name=api_name)
        
        logs = logs.order_by('-created_at')[:100]
        serializer = APILogSerializer(logs, many=True)
        return Response(serializer.data)

