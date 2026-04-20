import os
import json
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

CEREBRAS_API_KEY = os.getenv("CEREBRAS_API_KEY", "")
CEREBRAS_MODEL = "qwen-3-235b-a22b-instruct-2507"
CEREBRAS_API_URL = "https://api.cerebras.ai/v1/chat/completions"


class CerebrasClient:
    """Wrapper for Cerebras API to process standup transcripts."""
    
    def __init__(self):
        if not CEREBRAS_API_KEY:
            raise ValueError("CEREBRAS_API_KEY environment variable is not set")
        self.api_key = CEREBRAS_API_KEY
        self.model = CEREBRAS_MODEL
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    def process_transcript(self, transcript_text):
        """
        Send transcript to Cerebras API to extract structured standup report.
        
        Args:
            transcript_text (str): Raw standup meeting transcript
            
        Returns:
            dict: Parsed response containing speakers, action items, and summary
        """
        system_prompt = """You are an AI assistant specialized in converting raw meeting transcripts into structured daily standup reports.

Your job is to analyze the given transcript and extract meaningful, structured updates for a software development team.

Instructions:
1. Identify individual speakers (if names are present).
2. For each speaker, extract:
   - Yesterday's work
   - Today's plan
   - Blockers (if any)

3. If the information is unclear, infer cautiously but DO NOT hallucinate.

4. Keep the output concise, professional, and structured.

5. After processing all speakers, generate:
   - Key Action Items (bullet points)
   - Overall Summary (2–3 lines max)

Output MUST be valid JSON with the following structure:
{
    "speakers": [
        {
            "name": "Speaker Name",
            "yesterday": "What was done yesterday",
            "today": "What will be done today",
            "blockers": "Any blockers or empty string if none"
        }
    ],
    "action_items": [
        "Action item 1",
        "Action item 2"
    ],
    "summary": "Short 2-3 line summary of the meeting"
}

Return ONLY valid JSON, no additional text."""

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": f"Please analyze this standup transcript and extract the structured report:\n\n{transcript_text}"
                }
            ],
            "temperature": 0.3,
            "max_tokens": 2000
        }
        
        try:
            response = requests.post(
                CEREBRAS_API_URL,
                headers=self.headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            
            result = response.json()
            
            if "choices" in result and len(result["choices"]) > 0:
                content = result["choices"][0]["message"]["content"]
                # Parse JSON from response
                parsed = json.loads(content)
                return parsed
            else:
                raise ValueError("Unexpected response format from Cerebras API")
                
        except requests.exceptions.RequestException as e:
            raise Exception(f"API request failed: {str(e)}")
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse Cerebras response as JSON: {str(e)}")
