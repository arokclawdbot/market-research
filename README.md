# 📊 Market Research Skill

AI-powered research briefs and sentiment analysis for **stocks**, **commodities**, **crypto**, and **forex**.

Uses [Grok](https://x.ai) (xAI) for real-time X/Twitter sentiment and market analysis.

## Quick Install

### For Clawdbot Users

```bash
# Clone to your skills folder
git clone https://github.com/arokclawdbot/market-research.git ~/clawd/skills/market-research

# Install dependency
pip install openai

# Set your xAI API key
echo "XAI_API_KEY=your-key-here" > ~/.secrets/xai.env
```

### Standalone Use

```bash
git clone https://github.com/arokclawdbot/market-research.git
cd market-research
pip install openai
export XAI_API_KEY="your-key-here"
```

## Get an xAI API Key

1. Go to [console.x.ai](https://console.x.ai)
2. Sign up / sign in
3. Create an API key
4. Add credits ($5 minimum)

Grok has **real-time X/Twitter access** which makes sentiment analysis actually useful.

## Usage

### Research Brief (any asset)

```bash
python scripts/research.py brief --asset AAPL
python scripts/research.py brief --asset GOLD --save
python scripts/research.py brief --asset BTC
python scripts/research.py brief --asset "crude oil"
```

### Sentiment Scan

```bash
# Single asset
python scripts/sentiment.py asset --ticker TSLA
python scripts/sentiment.py asset --ticker NVDA --window 12h

# Trending in category
python scripts/sentiment.py trending --category stocks
python scripts/sentiment.py trending --category commodities --count 15
python scripts/sentiment.py trending --category crypto
```

### Macro Events

```bash
python scripts/events.py scan
python scripts/events.py scan --window 14d --save
```

## What You Get

### Asset Brief
- Current narrative and market perception
- X/Twitter sentiment breakdown (bulls vs bears)
- Key signals (flows, positioning, insider activity)
- Catalyst map (upcoming events)
- Risk analysis
- Clear verdict with conviction level

### Sentiment Scan
- Sentiment score (-1.0 to +1.0)
- Retail vs smart money analysis
- Narrative momentum
- Engagement quality assessment
- Trading signal

### Events Calendar
- Economic data releases
- Central bank decisions and speeches
- Major earnings
- Regulatory events
- Commodities-specific (OPEC, inventories)

## Customization

Edit the prompts in `scripts/*.py` to adjust:
- Output format
- Analysis depth
- Specific sectors to focus on
- Risk framing

See `references/prompts.md` for guidance.

## Updates

```bash
cd ~/clawd/skills/market-research
git pull
```

## Credits

Built by [AROK](https://github.com/arokclawdbot) for use with [Clawdbot](https://clawd.bot).

---

**Note:** Event dates should be verified against official calendars. AI can occasionally hallucinate specific dates.
