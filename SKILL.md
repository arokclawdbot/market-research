---
name: market-research
description: Generate research briefs, sentiment analysis, and market scans for stocks, commodities, crypto, and any tradeable asset. Uses AI to analyze X/Twitter sentiment, macro events, and market narratives. Use for pre-trade research, daily briefings, or sentiment checks on any ticker.
---

# Market Research Skill

Generate actionable research on any asset class - stocks, commodities, crypto, forex.

## Requirements

- **xAI API Key** (Grok) - provides real-time X/Twitter access for sentiment
- Python 3.10+ with `openai` package

## Setup

```bash
# Install dependency
pip install openai

# Set API key (or create .secrets/xai.env with XAI_API_KEY=xxx)
export XAI_API_KEY="your-key"
```

## Commands

### Asset Research Brief
```bash
python scripts/research.py brief --asset AAPL
python scripts/research.py brief --asset GOLD --save
python scripts/research.py brief --asset "natural gas" --save
```

### Sentiment Scan (X/Twitter)
```bash
python scripts/sentiment.py asset --ticker TSLA
python scripts/sentiment.py asset --ticker "crude oil" --window 12h
python scripts/sentiment.py trending --category stocks --count 10
python scripts/sentiment.py trending --category commodities
```

### Macro Events
```bash
python scripts/events.py scan
python scripts/events.py scan --save
```

## Output

Briefs include:
- Current narrative and market perception
- Sentiment breakdown (bulls vs bears, smart money vs retail)
- Key signals and flows
- Catalyst map (upcoming events)
- Risk analysis
- Clear verdict with time horizon

## Customization

Edit prompts in scripts to adjust:
- Output format
- Analysis depth
- Risk tolerance framing
- Specific sectors to focus on

## File Structure

```
market-research/
├── SKILL.md
├── scripts/
│   ├── research.py    # Asset briefs
│   ├── sentiment.py   # X/Twitter sentiment
│   └── events.py      # Macro events scanner
└── references/
    └── prompts.md     # Prompt templates (customize here)
```
