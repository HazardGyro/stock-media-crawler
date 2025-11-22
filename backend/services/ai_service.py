from typing import List
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class AIService:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-1.5-flash-001')
        else:
            self.model = None
            print("Warning: GEMINI_API_KEY not found. AI features will use fallback logic.")

    def expand_query(self, query: str) -> List[str]:
        """
        Expands a user query into multiple search terms using Gemini AI.
        Falls back to simple heuristics if API is unavailable or fails.
        """
        # 1. Try Gemini API
        if self.model:
            try:
                prompt = f"""
                You are an expert stock media curator. 
                I will give you a search query, and you must generate 3 specific, high-quality visual search terms 
                that would find the best stock images or videos for this concept.
                
                Rules:
                1. Return ONLY the 3 terms separated by commas.
                2. No numbering, no quotes, no extra text.
                3. Make the terms visually descriptive (e.g. instead of "sad", use "sad person rain window").
                4. Include the original query as one of the terms if it's already good.
                
                Query: "{query}"
                """
                
                response = self.model.generate_content(prompt)
                if response.text:
                    # Clean up response
                    terms = [t.strip() for t in response.text.split(',')]
                    # Ensure we have at least 3 terms
                    return terms[:4] 
            except Exception as e:
                print(f"Gemini API Error: {e}")
                # Fall through to fallback logic
        
        # 2. Fallback Logic (Heuristics)
        print(f"Using fallback expansion for '{query}'")
        base_terms = [query]
        words = query.split()
        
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
            base_terms.append(f"{query} aesthetic")
            
        return list(set(base_terms))[:3]

    def get_suggestions(self, query: str) -> List[str]:
        """
        Generates autocomplete suggestions for a partial query.
        """
        if not query or len(query) < 2:
            return []

        # 1. Try Gemini API
        if self.model:
            try:
                prompt = f"""
                Provide 5 popular and relevant stock photo search queries that start with or are related to: "{query}"
                Rules:
                1. Return ONLY the 5 terms separated by commas.
                2. No numbering, no quotes.
                3. Keep them short (2-4 words).
                """
                
                response = self.model.generate_content(prompt)
                if response.text:
                    return [t.strip() for t in response.text.split(',')][:5]
            except Exception as e:
                print(f"Gemini Suggestion Error: {e}")
        
        # 2. Fallback
        return [f"{query} wallpaper", f"{query} background", f"{query} aesthetic", f"{query} nature", f"{query} dark"]
