from dataclasses import dataclass
from datetime import datetime, timezone

@dataclass
class CognitiveResponse:
    message: str
    timestamp: datetime
    success: bool = True
    
    
class CognitiveEngine:
    
    def process(self, user_input: str) -> CognitiveResponse:
        """
        process an incoming user message.
        """
        
        if not isinstance(user_input, str):
            raise TypeError("User input must be a string.")
        
        message = user_input.strip()
        
        if not message:
            raise ValueError("User input cannot be empty.")
        
        response = CognitiveResponse(
            message=f"Received: {message}",
            timestamp=datetime.now(timezone.utc)
        )
        
        return response