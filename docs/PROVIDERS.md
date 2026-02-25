# Provider Setup Guide

## Kimi (Moonshot AI)

### 1. Get API Key
1. Go to https://platform.moonshot.cn
2. Sign up and create an account
3. Navigate to API Keys section
4. Generate a new key

### 2. Pricing
- **kimi-k2.5**: ~$0.015 per 1K tokens
- 256K context window
- Good for long papers

### 3. Test
```python
from src.ape_ai_client import KimiProvider

kimi = KimiProvider(api_key="sk-your-key")
response = kimi.generate("Explain DiD methodology")
print(response)
```

---

## Minimax

### 1. Get API Key
1. Go to https://www.minimax.chat
2. Sign up and create an account
3. Get API key and Group ID from dashboard

### 2. Pricing
- **abab6.5s-chat**: ~$0.008 per 1K tokens
- Cheapest option
- Good for code review

### 3. Test
```python
from src.ape_ai_client import MinimaxProvider

minimax = MinimaxProvider(
    api_key="your-key",
    group_id="your-group-id"
)
response = minimax.generate("Review this code: print('hello')")
print(response)
```

---

## Gemini (Google)

### 1. Get API Key
1. Go to https://aistudio.google.com/app/apikey
2. Sign in with Google account
3. Create new API key

### 2. Pricing
- **gemini-1.5-flash**: ~$0.005 per 1K tokens
- 2M token context (largest)
- Fast responses

### 3. Test
```python
from src.ape_ai_client import GeminiProvider

gemini = GeminiProvider(api_key="your-key")
response = gemini.generate("Judge which paper is better")
print(response)
```

---

## Cost Comparison

| Provider | Cost/1K tokens | Best For |
|----------|---------------|----------|
| Kimi K2.5 | $0.015 | Long papers |
| Minimax | $0.008 | Code review |
| Gemini Flash | $0.005 | Judging |
| Claude 3.5 | $0.080 | Quality |
| GPT-4o | $0.050 | Quality |

**Total for 100 papers using Kimi/Minimax/Gemini: ~$25/month**

vs **Claude/GPT only: ~$80/month**
