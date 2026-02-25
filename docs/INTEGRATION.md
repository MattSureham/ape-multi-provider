# Integration Guide

## Step-by-Step: Add Multi-Provider Support to APE

### Step 1: Clone APE Repository

```bash
git clone https://github.com/SocialCatalystLab/ape-papers.git
cd ape-papers
```

### Step 2: Install Multi-Provider Extension

```bash
# Clone this repo alongside APE
git clone https://github.com/MattSureham/ape-multi-provider.git

# Copy files to APE
cp ape-multi-provider/config/ape-multi-provider.yaml ape-papers/config.yaml
cp ape-multi-provider/src/ape_ai_client.py ape-papers/src/ape/
```

### Step 3: Modify APE's AI Client

Edit `ape-papers/src/ape/ai_client.py`:

```python
# Add import at top
from ape.ape_ai_client import APEAIClient

# In your model initialization, add:
if model_config['api_type'] in ['kimi', 'minimax', 'gemini']:
    return APEAIClient(model_config)
# else use existing APE client
```

### Step 4: Set Environment Variables

```bash
# New providers
export KIMI_API_KEY="sk-your-kimi-key"
export MINIMAX_API_KEY="your-minimax-key"
export MINIMAX_GROUP_ID="your-group-id"
export GEMINI_API_KEY="your-gemini-key"

# Existing providers (for fallback)
export ANTHROPIC_API_KEY="sk-ant-..."
export OPENAI_API_KEY="sk-..."
```

### Step 5: Run APE

```bash
cd ape-papers
python -m ape.tournament --config config.yaml --matches 10
```

## Troubleshooting

**"Kimi API key not found"**
```bash
echo $KIMI_API_KEY  # Should show your key
# If empty, add to ~/.bashrc and reload
```

**"Minimax group_id missing"**
```bash
export MINIMAX_GROUP_ID="your-group-id"
# Find this in your Minimax dashboard
```

**Rate limiting errors**
- Lower `daily_matches` in config.yaml
- Add `sleep` between requests
- Use multiple API keys

## Verification

Test each provider:

```python
from src.ape.ape_ai_client import KimiProvider, MinimaxProvider, GeminiProvider

# Test Kimi
kimi = KimiProvider()
print(kimi.generate("Hello"))

# Test Minimax  
minimax = MinimaxProvider()
print(minimax.generate("Hello"))

# Test Gemini
gemini = GeminiProvider()
print(gemini.generate("Hello"))
```

All should return text responses.
