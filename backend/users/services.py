import google.generativeai as genai
from decouple import config
import logging

logger = logging.getLogger(__name__)


class GeminiService:
    """Service for Google Gemini AI integration"""
    
    def __init__(self):
        api_key = config('GOOGLE_GEMINI_API_KEY', default='')
        if api_key:
            genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
    
    def process_message(self, user_message: str, user) -> str:
        """Process user message and get AI response"""
        try:
            prompt = self._build_prompt(user_message, user)
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Error processing message: {str(e)}")
            return f"I encountered an error: {str(e)}"
    
    def _build_prompt(self, user_message: str, user) -> str:
        """Build prompt with context"""
        system_prompt = """You are a helpful maritime vessel tracking assistant. You help users track vessels, 
        get route information, predict ETAs, and manage alerts. Always be specific and provide relevant data 
        from maritime databases. Be concise and professional."""
        
        return f"""{system_prompt}

User: {user_message}

Please provide a helpful response about maritime vessel tracking."""
    
    def get_message_type(self, message: str) -> str:
        """Determine the type of message"""
        message_lower = message.lower()
        
        if any(word in message_lower for word in ['vessel', 'ship', 'boat', 'track']):
            return 'vessel_search'
        elif any(word in message_lower for word in ['route', 'path', 'track']):
            return 'route_info'
        elif any(word in message_lower for word in ['eta', 'arrive', 'time']):
            return 'eta_prediction'
        elif any(word in message_lower for word in ['alert', 'warning', 'danger']):
            return 'alert_query'
        
        return 'general'

