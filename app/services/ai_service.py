import os
import requests
import json
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

class AIService:
    @staticmethod
    def triage_incident(issue: str, logs: Optional[str] = None, metrics: Optional[str] = None):
        prompt = f"""
        You are an expert SRE / DevOps engineer. Triage the following incident.
        
        ISSUE: {issue}
        LOGS: {logs if logs else "No logs provided"}
        METRICS: {metrics if metrics else "No metrics provided"}
        
        Provide a response in strictly the following JSON format:
        {{
            "summary": "Short summary of the incident",
            "probable_causes": "List or description of likely causes",
            "next_actions": "Recommended immediate steps to mitigate"
        }}
        """
        
        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://opspilot.ai",
            "X-Title": "OpsPilot"
        }
        
        payload = {
            "model": "meta-llama/llama-3.1-8b-instruct:free",
            "messages": [{"role": "user", "content": prompt}]
        }
        
        try:
            response = requests.post(OPENROUTER_URL, headers=headers, data=json.dumps(payload))
            response.raise_for_status()
            result = response.json()
            content = result['choices'][0]['message']['content']
            
            # Robust JSON extraction
            try:
                # Find start and end of JSON object
                start = content.find('{')
                end = content.rfind('}') + 1
                if start != -1 and end != 0:
                    json_str = content[start:end]
                    return json.loads(json_str)
                return json.loads(content)
            except:
                print(f"Failed to parse AI response as JSON: {content}")
                raise Exception("JSON parse error")

        except Exception as e:
            print(f"Error calling OpenRouter: {e}")
            return {
                "summary": f"Incident triage for: {issue}",
                "probable_causes": "Analysis currently unavailable",
                "next_actions": "Consult system logs and standard runbooks"
            }
