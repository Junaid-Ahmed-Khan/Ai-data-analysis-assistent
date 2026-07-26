import json
import requests

class AIExplainer:
    def __init__(self, api_key):
        self.api_key = api_key
        self.url = "https://api.groq.com/openai/v1/chat/completions"
        self.model = "llama-3.3-70b-versatile"
    def explain(self, visualization_json):
        prompt = f"""
You are an expert data analyst.
Below is metadata describing a visualization generated from a dataset.
Visualization JSON:
{json.dumps(visualization_json, indent=4)}
Write a professional explanation.
Requirements:
- Explain what the chart represents.
- Mention the highest and lowest values if available.
- Mention one useful insight.
- Keep it under 100 words.
- Do not mention JSON.
- Use simple English.
"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": "You are an expert data analyst."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.3,
            "max_tokens": 200
        }
        try:
            response = requests.post(
                self.url,
                headers=headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except requests.exceptions.HTTPError:
            try:
                return response.json()["error"]["message"]
            except Exception:
                return f"HTTP Error {response.status_code}"
        except requests.exceptions.Timeout:
            return "The AI request timed out."
        except requests.exceptions.ConnectionError:
            return "Unable to connect to the Groq API."
        except Exception as e:
            return str(e)