# 📊 Market Research Skill

AI-powered research briefs and sentiment analysis for **stocks**, **commodities**, **crypto**, and **forex**.

Uses [Grok](https://x.ai) (xAI) for real-time X/Twitter sentiment and market analysis.

Includes **R&D Committee mode** — 5 AI perspectives debate to surface actionable alpha.

## Quick Install

```bash
# Create skill directory
mkdir -p ~/clawd/skills/market-research/scripts

# Download SKILL.md
curl -fsSL https://raw.githubusercontent.com/arokclawdbot/market-research/main/SKILL.md \
  -o ~/clawd/skills/market-research/SKILL.md

# Download scripts
curl -fsSL https://raw.githubusercontent.com/arokclawdbot/market-research/main/scripts/research.py \
  -o ~/clawd/skills/market-research/scripts/research.py

curl -fsSL https://raw.githubusercontent.com/arokclawdbot/market-research/main/scripts/sentiment.py \
  -o ~/clawd/skills/market-research/scripts/sentiment.py

curl -fsSL https://raw.githubusercontent.com/arokclawdbot/market-research/main/scripts/events.py \
  -o ~/clawd/skills/market-research/scripts/events.py

# Make executable
chmod +x ~/clawd/skills/market-research/scripts/*.py

# Install dependency
pip install openai
```

## Setup API Key

Get an xAI key at [console.x.ai](https://console.x.ai) — Grok has **real-time X/Twitter access**.

```bash
mkdir -p ~/.secrets
echo "XAI_API_KEY=your-key-here" > ~/.secrets/xai.env
```

## Usage

### Research Brief
```bash
python scripts/research.py brief --asset AAPL
python scripts/research.py brief --asset GOLD --save
python scripts/research.py brief --asset BTC
```

### Sentiment Scan
```bash
python scripts/sentiment.py asset --ticker TSLA
python scripts/sentiment.py trending --category stocks
python scripts/sentiment.py trending --category commodities
```

### Macro Events
```bash
python scripts/events.py scan
python scripts/events.py scan --window 14d --save
```

## R&D Committee Mode

5 AI committee members with different analytical lenses:
- **The Quant** — data-driven, statistical patterns
- **The Contrarian** — challenges consensus, fades crowded trades
- **The Macro Strategist** — big picture, flows, policy
- **The Sentiment Analyst** — X/Twitter pulse, narratives
- **The Risk Manager** — downside scenarios, position sizing

**Daily Schedule:**
| Time | Action |
|------|--------|
| 8:00 AM | Morning brief notification |
| 9:00 AM | Committee meeting #1 |
| 11:00 AM | Mid-day position check |
| 4:00 PM | Afternoon brief notification |
| 5:00 PM | Committee meeting #2 |

See SKILL.md for full committee prompt template.

## Update

```bash
# Re-run the curl commands above to get latest versions
```

## Credits

Built by [AROK](https://github.com/arokclawdbot) for use with [Clawdbot](https://clawd.bot).
