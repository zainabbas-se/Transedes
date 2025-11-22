import requests
import os
from dotenv import load_dotenv

load_dotenv()

# Use your local LibreTranslate instance (recommended)
API_URL = os.getenv("TRANSLATION_API_URL", "http://localhost:5000/translate")
API_KEY = os.getenv("TRANSLATION_API_KEY", "")

def translate_text(text: str, source: str = "en", target: str = "es") -> str:
    """Translate text using LibreTranslate or a free translation API."""
    if not text.strip():
        raise ValueError("Cannot translate empty text.")
    if source == target:
        raise ValueError("Source and target languages must be different.")

    payload = {
        "q": text,
        "source": source,
        "target": target,
        "format": "text"
    }

    # Only add API key if it's provided (required for public LibreTranslate instance)
    if API_KEY and API_KEY.strip():
        payload["api_key"] = API_KEY.strip()

    headers = {"Content-Type": "application/json"}

    try:
        resp = requests.post(API_URL, json=payload, headers=headers, timeout=20)
        
        # Try to get error details from the response
        try:
            error_data = resp.json()
            if "error" in error_data:
                error_msg = error_data.get("error", "Unknown API error")
                raise RuntimeError(f"Translation API request failed: {error_msg}")
        except (ValueError, KeyError):
            pass  # Not JSON or no error field, continue with raise_for_status
        
        resp.raise_for_status()
        data = resp.json()
        if "translatedText" in data:
            return data["translatedText"]
        else:
            raise RuntimeError(f"Unexpected response format: {data}")
    except requests.exceptions.HTTPError as e:
        # Try to extract error message from response
        try:
            error_data = e.response.json()
            error_msg = error_data.get("error", f"HTTP {e.response.status_code}: {e.response.reason}")
        except (ValueError, AttributeError):
            error_msg = f"HTTP {e.response.status_code}: {e.response.reason}" if hasattr(e, 'response') else str(e)
        raise RuntimeError(f"Translation API request failed: {error_msg}")
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Translation request failed: {e}")
