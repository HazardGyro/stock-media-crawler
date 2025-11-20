from typing import List
import random

class AIService:
    def expand_query(self, query: str) -> List[str]:
        """
        Expands a user query into multiple search terms using simple heuristics 
        or a mock AI response for this demo.
        """
        # In a real app, call OpenAI/Gemini here.
        # For this demo, we'll use some simple keyword expansion logic.
        
        base_terms = [query]
        words = query.split()
        
        # Mock expansion logic
        if "construction" in query.lower():
            base_terms.extend(["building site", "worker", "architecture", "engineering"])
        elif "nature" in query.lower():
            base_terms.extend(["forest", "landscape", "outdoors", "scenic"])
        elif "office" in query.lower():
            base_terms.extend(["business", "workplace", "computer", "meeting"])
        elif "happy" in query.lower():
            base_terms.extend(["joy", "smile", "people", "celebration"])
            
        # Add some generic variations if it's short
        if len(words) == 1:
            base_terms.append(f"{query} wallpaper")
            base_terms.append(f"{query} background")
            
        return list(set(base_terms))[:3] # Return top 3 unique terms
