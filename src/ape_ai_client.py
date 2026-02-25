"""
APE Multi-Provider AI Client
Extends APE to support Kimi, Minimax, Gemini
Drop-in replacement for APE's existing AI client
"""

import os
import requests
import json
from typing import Dict, List, Optional
from abc import ABC, abstractmethod


class BaseAIProvider(ABC):
    """Abstract base class for AI providers"""
    
    @abstractmethod
    def generate(self, prompt: str, system: str = "", max_tokens: int = 4096) -> str:
        pass


class KimiProvider(BaseAIProvider):
    """Kimi K2.5 provider - OpenAI-compatible API"""
    
    def __init__(self, api_key: str = None, model: str = "kimi-k2.5"):
        self.api_key = api_key or os.getenv("KIMI_API_KEY")
        self.model = model
        self.base_url = "https://api.kimi.com/v1"
    
    def generate(self, prompt: str, system: str = "", max_tokens: int = 4096) -> str:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})
        
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": 0.7
        }
        
        response = requests.post(
            f"{self.base_url}/chat/completions",
            headers=headers,
            json=payload,
            timeout=120
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]


class MinimaxProvider(BaseAIProvider):
    """Minimax provider - Chinese LLM with cost-effective pricing"""
    
    def __init__(self, api_key: str = None, group_id: str = None, model: str = "abab6.5s-chat"):
        self.api_key = api_key or os.getenv("MINIMAX_API_KEY")
        self.group_id = group_id or os.getenv("MINIMAX_GROUP_ID")
        self.model = model
        self.base_url = "https://api.minimax.chat/v1"
    
    def generate(self, prompt: str, system: str = "", max_tokens: int = 4096) -> str:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        messages = []
        if system:
            messages.append({"sender_type": "USER", "text": system})
        messages.append({"sender_type": "USER", "text": prompt})
        
        payload = {
            "model": self.model,
            "messages": messages,
            "tokens_to_generate": max_tokens,
            "temperature": 0.5
        }
        
        url = f"{self.base_url}/text/chatcompletion_v2?GroupId={self.group_id}"
        
        response = requests.post(url, headers=headers, json=payload, timeout=120)
        response.raise_for_status()
        return response.json()["reply"]


class GeminiProvider(BaseAIProvider):
    """Google Gemini provider - fast judging"""
    
    def __init__(self, api_key: str = None, model: str = "gemini-1.5-flash"):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.model = model
        self.base_url = "https://generativelanguage.googleapis.com/v1beta"
    
    def generate(self, prompt: str, system: str = "", max_tokens: int = 4096) -> str:
        url = f"{self.base_url}/models/{self.model}:generateContent"
        
        contents = [{"role": "user", "parts": [{"text": prompt}]}]
        
        payload = {
            "contents": contents,
            "generationConfig": {
                "maxOutputTokens": max_tokens,
                "temperature": 0.3
            }
        }
        
        response = requests.post(
            f"{url}?key={self.api_key}",
            headers={"Content-Type": "application/json"},
            json=payload,
            timeout=120
        )
        response.raise_for_status()
        result = response.json()
        return result["candidates"][0]["content"]["parts"][0]["text"]


class APEAIClient:
    """
    APE-compatible AI client with multi-provider support
    Drop-in replacement for APE's existing client
    """
    
    PROVIDERS = {
        "anthropic": None,  # Use APE's existing Anthropic client
        "openai": None,     # Use APE's existing OpenAI client
        "kimi": KimiProvider,
        "minimax": MinimaxProvider,
        "gemini": GeminiProvider
    }
    
    def __init__(self, config: Dict):
        """
        Initialize with APE config
        
        Args:
            config: Dict with 'api_type', 'api_key', 'model', etc.
        """
        self.config = config
        self.provider = self._create_provider()
    
    def _create_provider(self) -> BaseAIProvider:
        """Create appropriate provider based on config"""
        api_type = self.config.get("api_type", "openai")
        
        if api_type == "kimi":
            return KimiProvider(
                api_key=self.config.get("api_key"),
                model=self.config.get("model", "kimi-k2.5")
            )
        elif api_type == "minimax":
            return MinimaxProvider(
                api_key=self.config.get("api_key"),
                group_id=self.config.get("group_id"),
                model=self.config.get("model", "abab6.5s-chat")
            )
        elif api_type == "gemini":
            return GeminiProvider(
                api_key=self.config.get("api_key"),
                model=self.config.get("model", "gemini-1.5-flash")
            )
        else:
            # Fall back to original APE providers
            raise ValueError(f"Use APE's native client for {api_type}")
    
    def generate(self, prompt: str, system: str = "", max_tokens: int = 4096) -> str:
        """Generate text - compatible with APE's existing interface"""
        return self.provider.generate(prompt, system, max_tokens)
    
    def generate_with_fallback(self, prompt: str, system: str = "", 
                              max_tokens: int = 4096,
                              fallback_config: Dict = None) -> str:
        """Generate with automatic fallback on failure"""
        try:
            return self.generate(prompt, system, max_tokens)
        except Exception as e:
            if fallback_config:
                print(f"⚠️  Primary failed ({e}), trying fallback...")
                fallback_client = APEAIClient(fallback_config)
                return fallback_client.generate(prompt, system, max_tokens)
            raise


# Convenience functions for APE integration
def create_ape_client(model_name: str, config_dict: Dict) -> APEAIClient:
    """
    Factory function to create APE-compatible client
    
    Usage in APE:
        client = create_ape_client("kimi", config['models']['kimi'])
        paper = client.generate(prompt, system_prompt)
    """
    return APEAIClient(config_dict)


# Example usage for APE
if __name__ == "__main__":
    # Test Kimi
    print("Testing Kimi K2.5...")
    kimi = KimiProvider()
    try:
        result = kimi.generate("Explain difference-in-differences in 2 sentences.")
        print(f"✅ Kimi works: {result[:100]}...")
    except Exception as e:
        print(f"❌ Kimi error: {e}")
    
    # Test Minimax
    print("\nTesting Minimax...")
    minimax = MinimaxProvider()
    try:
        result = minimax.generate("Explain regression discontinuity briefly.")
        print(f"✅ Minimax works: {result[:100]}...")
    except Exception as e:
        print(f"❌ Minimax error: {e}")
    
    # Test Gemini
    print("\nTesting Gemini...")
    gemini = GeminiProvider()
    try:
        result = gemini.generate("What makes a good economics paper?")
        print(f"✅ Gemini works: {result[:100]}...")
    except Exception as e:
        print(f"❌ Gemini error: {e}")
