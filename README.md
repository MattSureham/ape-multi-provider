# APE Multi-Provider Extension

Extended [APE (Automated Paper Evaluation)](https://github.com/SocialCatalystLab/ape-papers) to support multiple AI providers including **Kimi K2.5**, **Minimax**, and **Gemini**.

## 💰 Cost Savings

| Setup | Monthly Cost (100 papers) |
|-------|--------------------------|
| Original (Claude/GPT only) | ~$80 |
| **Multi-Provider** | **~$25** |
| **Savings** | **~70%** |

## 🚀 Quick Start

### 1. Install

```bash
git clone https://github.com/MattSureham/ape-multi-provider.git
cd ape-multi-provider
pip install -r requirements.txt
```

### 2. Configure API Keys

```bash
export KIMI_API_KEY="sk-your-key"
export MINIMAX_API_KEY="your-key"
export MINIMAX_GROUP_ID="your-group-id"
export GEMINI_API_KEY="your-key"
```

### 3. Use with APE

Replace APE's config with the multi-provider version:

```bash
cp config/ape-multi-provider.yaml /path/to/ape/config.yaml
cp src/ape_ai_client.py /path/to/ape/src/
```

## 📁 Repository Structure

```
.
├── README.md                    # This file
├── config/
│   └── ape-multi-provider.yaml  # APE config with new providers
├── src/
│   └── ape_ai_client.py         # Multi-provider client
├── examples/
│   └── usage.py                 # Usage examples
├── tests/
│   └── test_providers.py        # Provider tests
└── requirements.txt             # Dependencies
```

## 🔧 Provider Configuration

| Role | Provider | Model | Cost |
|------|----------|-------|------|
| Paper Generator | Kimi | k2.5 | $0.015/1K tokens |
| Code Reviewer | Minimax | abab6.5s-chat | $0.008/1K tokens |
| Judge | Gemini | 1.5-flash | $0.005/1K tokens |
| Fallback | Claude | 3.5-sonnet | $0.08/1K tokens |

## 📖 Documentation

- [Integration Guide](docs/INTEGRATION.md) - Step-by-step APE integration
- [Provider Setup](docs/PROVIDERS.md) - API key setup for each provider
- [Cost Analysis](docs/COSTS.md) - Detailed cost breakdown

## 🦆 Built with DuckVibe

This extension was built using the [DuckVibe](https://github.com/MattSureham/duckvibe) multi-agent pipeline system.

## License

MIT - Same as original APE project
