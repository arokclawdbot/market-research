---
name: market-research
description: Generate research briefs, sentiment analysis, and market scans for stocks, commodities, crypto, and any tradeable asset. Uses AI to analyze X/Twitter sentiment, macro events, and market narratives. Includes R&D Committee mode where multiple AI models debate to surface alpha. Use for pre-trade research, daily briefings, or sentiment checks on any ticker.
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

# Set API key (create file or export env var)
mkdir -p ~/.secrets && echo "XAI_API_KEY=your-key-here" > ~/.secrets/xai.env

# Or export directly
export XAI_API_KEY="your-key-here"
```

Get an xAI key at [console.x.ai](https://console.x.ai) — Grok has real-time X/Twitter access.

---

## R&D Committee Mode

A structured approach where multiple AI perspectives debate to surface actionable alpha on stocks, commodities, and growing X/Twitter accounts to follow.

### How It Works

1. **5 AI "committee members"** with different analytical lenses:
   - **The Quant** — data-driven, statistical patterns, backtesting
   - **The Contrarian** — challenges consensus, looks for crowded trades
   - **The Macro Strategist** — big picture, flows, policy implications
   - **The Sentiment Analyst** — X/Twitter pulse, narrative shifts, influencer tracking
   - **The Risk Manager** — what could go wrong, position sizing, correlation risks

2. **Daily Schedule:**
   - **8:00 AM** — Morning brief notification (pre-market prep)
   - **9:00 AM** — Committee meeting #1 (rotating member proposes idea, all 5 debate)
   - **11:00 AM** — Mid-day check notification (current positions, alerts)
   - **4:00 PM** — Afternoon brief notification (end of day wrap)
   - **5:00 PM** — Committee meeting #2 (review day, propose overnight/next-day ideas)

3. **Each meeting produces:**
   - One new actionable idea (from rotating proposer)
   - Debate summary with bull/bear cases
   - Consensus rating (Strong Buy → Strong Sell)
   - Dissenting opinions logged
   - X accounts to follow for this thesis

### Setting Up Committee Notifications

Use cron jobs or your agent's scheduler:

```bash
# Morning brief (8am)
0 8 * * * /path/to/research.py brief --asset WATCHLIST --output morning-brief

# Committee meeting #1 (9am)  
0 9 * * * /path/to/committee.py meet --session morning

# Mid-day check (11am)
0 11 * * * /path/to/committee.py check --positions

# Afternoon brief (4pm)
0 16 * * * /path/to/research.py brief --asset WATCHLIST --output afternoon-brief

# Committee meeting #2 (5pm)
0 17 * * * /path/to/committee.py meet --session afternoon
```

### Committee Meeting Prompt Template

Use this prompt to run committee sessions with your preferred AI:

```
You are facilitating an R&D Committee meeting with 5 perspectives:

1. THE QUANT - Focus on: price patterns, volume analysis, statistical edges, backtested setups
2. THE CONTRARIAN - Focus on: crowded trades to fade, consensus assumptions to challenge, unloved assets
3. THE MACRO STRATEGIST - Focus on: policy impacts, sector rotation, cross-asset flows, big picture trends
4. THE SENTIMENT ANALYST - Focus on: X/Twitter narrative shifts, influencer positions, retail vs smart money
5. THE RISK MANAGER - Focus on: downside scenarios, correlation risks, position sizing, stop levels

TODAY'S ROTATING PROPOSER: [Quant/Contrarian/Macro/Sentiment/Risk - rotate daily]

TASK: 
1. Proposer presents ONE actionable idea (stock, commodity, or short candidate)
2. Each other member responds with their perspective (2-3 sentences each)
3. Debate any disagreements
4. Reach a consensus rating: STRONG BUY / BUY / HOLD / SELL / STRONG SELL
5. Log any strong dissents
6. Recommend 2-3 X/Twitter accounts to follow for this thesis

OUTPUT FORMAT:

## Idea: [Asset/Trade]
**Proposed by:** [Role]
**Thesis:** [1-2 sentences]

### Committee Debate
**Quant:** ...
**Contrarian:** ...
**Macro:** ...
**Sentiment:** ...
**Risk:** ...

### Consensus
**Rating:** [STRONG BUY/BUY/HOLD/SELL/STRONG SELL]
**Conviction:** [High/Medium/Low]
**Dissents:** [Any strong disagreements]

### Action Items
- Entry: ...
- Target: ...
- Stop: ...
- Position size: ...

### X Accounts to Follow
- @account1 - why
- @account2 - why
- @account3 - why
```

---

## Standard Commands

### Asset Research Brief
```bash
python scripts/research.py brief --asset AAPL
python scripts/research.py brief --asset GOLD --save
python scripts/research.py brief --asset "crude oil"
python scripts/research.py brief --asset BTC
```

### X/Twitter Sentiment
```bash
# Single asset deep-dive
python scripts/sentiment.py asset --ticker TSLA
python scripts/sentiment.py asset --ticker "natural gas" --window 12h

# Trending by category
python scripts/sentiment.py trending --category stocks
python scripts/sentiment.py trending --category commodities --count 15
python scripts/sentiment.py trending --category crypto
```

### Macro Events Calendar
```bash
python scripts/events.py scan
python scripts/events.py scan --window 14d --save
```

---

## Output Examples

### Asset Brief includes:
- **Current narrative** — what's the dominant story
- **Sentiment breakdown** — bulls vs bears, smart money vs retail
- **Key signals** — flows, positioning, insider activity
- **Catalyst map** — upcoming events with impact ratings
- **Risk analysis** — what could go wrong
- **Verdict** — clear stance with conviction level

### Sentiment Scan includes:
- Sentiment score (-1.0 to +1.0)
- Voice analysis (retail vs institutional)
- Narrative momentum
- Engagement quality
- Trading signal

---

## Scripts

### scripts/research.py

```python
#!/usr/bin/env python3
"""
Market Research - Asset analysis briefs using Grok (xAI)
Works for stocks, commodities, crypto, forex, and any tradeable asset.
"""

import os
import sys
import argparse
from datetime import datetime, timezone
from pathlib import Path

try:
    from openai import OpenAI
except ImportError:
    print("ERROR: openai package required. Run: pip install openai")
    sys.exit(1)


def get_api_key():
    """Load xAI API key from env or secrets file"""
    key = os.environ.get('XAI_API_KEY')
    if key:
        return key
    
    for secrets_path in [
        Path.home() / '.secrets' / 'xai.env',
        Path.cwd() / '.secrets' / 'xai.env',
    ]:
        if secrets_path.exists():
            for line in secrets_path.read_text().splitlines():
                if line.startswith('XAI_API_KEY='):
                    return line.split('=', 1)[1].strip()
    return None


BRIEF_PROMPT = """You are a professional market analyst with access to real-time X/Twitter data and market information.

Current time: {datetime} UTC
Asset to analyze: {asset}
Asset type: {asset_type}

Generate a comprehensive but concise research brief.

ANALYSIS FRAMEWORK:

1. CURRENT NARRATIVE
What's the dominant story around this asset right now? What do people believe?
For stocks: earnings outlook, sector trends, management sentiment
For commodities: supply/demand dynamics, geopolitical factors, seasonal patterns
For crypto: protocol updates, ecosystem growth, regulatory climate

2. SENTIMENT BREAKDOWN
Analyze X/Twitter sentiment:
- Overall tone: bullish/bearish/neutral with confidence level
- Who's talking: institutional accounts, retail traders, analysts, insiders
- Quality of discourse: informed analysis vs noise/hype
- Notable disagreements or contrarian views

3. KEY SIGNALS
For stocks: earnings whispers, analyst actions, insider transactions, options flow
For commodities: inventory data, production reports, weather impacts, trade flows
For crypto: on-chain metrics, whale movements, funding rates, TVL changes

4. CATALYST MAP
Upcoming events that could move the asset (next 2 weeks):
- Scheduled: earnings, economic data, Fed meetings, product launches
- Potential: regulatory decisions, geopolitical developments
Rate each: High/Medium/Low impact

5. RISK ANALYSIS
What could go wrong? What are people ignoring?
- Crowded positioning risks
- Consensus assumptions that might be wrong
- Tail risks not priced in

6. VERDICT
Clear stance: BULLISH / BEARISH / NEUTRAL
Conviction: High / Medium / Low
Time horizon: Days / Weeks / Months
What would change your view?

OUTPUT STYLE:
- Direct, no hedging language
- Data over opinions
- Specific price levels or targets when relevant
- No disclaimers or generic caveats
"""


def detect_asset_type(asset: str) -> str:
    """Guess asset type from name"""
    asset_lower = asset.lower()
    
    crypto_keywords = ['btc', 'eth', 'sol', 'bitcoin', 'ethereum', 'crypto', 'token', 'coin']
    commodity_keywords = ['gold', 'silver', 'oil', 'gas', 'wheat', 'corn', 'copper', 'platinum']
    forex_keywords = ['usd', 'eur', 'gbp', 'jpy', 'forex', 'fx']
    
    if any(kw in asset_lower for kw in crypto_keywords):
        return "cryptocurrency"
    elif any(kw in asset_lower for kw in commodity_keywords):
        return "commodity"
    elif any(kw in asset_lower for kw in forex_keywords):
        return "forex"
    else:
        return "stock/equity"


def run_grok(prompt: str) -> str:
    """Call Grok API via xAI"""
    api_key = get_api_key()
    if not api_key:
        return "ERROR: No XAI_API_KEY found. Set env var or create ~/.secrets/xai.env"
    
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.x.ai/v1"
    )
    
    response = client.chat.completions.create(
        model="grok-3-latest",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=4000
    )
    
    return response.choices[0].message.content


def generate_brief(asset: str, asset_type: str = None) -> str:
    """Generate research brief for asset"""
    if not asset_type:
        asset_type = detect_asset_type(asset)
    
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    prompt = BRIEF_PROMPT.format(
        datetime=now,
        asset=asset.upper(),
        asset_type=asset_type
    )
    
    return run_grok(prompt)


def save_brief(content: str, asset: str, output_dir: Path = None):
    """Save brief to file"""
    if output_dir is None:
        output_dir = Path.cwd() / 'research' / 'briefs'
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    filename = f"{date}-{asset.upper().replace(' ', '-').replace('/', '-')}.md"
    path = output_dir / filename
    
    header = f"# {asset.upper()} Research Brief\\n\\nGenerated: {datetime.now(timezone.utc).isoformat()}Z\\n\\n---\\n\\n"
    path.write_text(header + content)
    print(f"Saved to {path}")


def main():
    parser = argparse.ArgumentParser(description="Market Research Brief Generator")
    parser.add_argument("command", choices=["brief"], help="Command to run")
    parser.add_argument("--asset", "-a", required=True, help="Asset to analyze (e.g., AAPL, GOLD, BTC)")
    parser.add_argument("--type", "-t", choices=["stock", "commodity", "crypto", "forex"], 
                        help="Asset type (auto-detected if not specified)")
    parser.add_argument("--save", "-s", action="store_true", help="Save output to file")
    parser.add_argument("--output-dir", "-o", type=Path, help="Output directory for saved files")
    
    args = parser.parse_args()
    
    if args.command == "brief":
        result = generate_brief(args.asset, args.type)
        print(result)
        
        if args.save:
            save_brief(result, args.asset, args.output_dir)


if __name__ == "__main__":
    main()
```

### scripts/sentiment.py

```python
#!/usr/bin/env python3
"""
Market Sentiment Scanner - X/Twitter sentiment analysis using Grok (xAI)
Works for stocks, commodities, crypto, and any tradeable asset.
"""

import os
import sys
import argparse
from datetime import datetime, timezone
from pathlib import Path

try:
    from openai import OpenAI
except ImportError:
    print("ERROR: openai package required. Run: pip install openai")
    sys.exit(1)


def get_api_key():
    """Load xAI API key from env or secrets file"""
    key = os.environ.get('XAI_API_KEY')
    if key:
        return key
    
    for secrets_path in [
        Path.home() / '.secrets' / 'xai.env',
        Path.cwd() / '.secrets' / 'xai.env',
    ]:
        if secrets_path.exists():
            for line in secrets_path.read_text().splitlines():
                if line.startswith('XAI_API_KEY='):
                    return line.split('=', 1)[1].strip()
    return None


ASSET_SENTIMENT_PROMPT = """You are a sentiment analyst with access to real-time X/Twitter data.

Current time: {datetime} UTC
Asset: {ticker}
Time window: Past {window}

Analyze X/Twitter sentiment for this asset.

PROVIDE:

1. SENTIMENT SCORE
Scale: -1.0 (extremely bearish) to +1.0 (extremely bullish)
Include confidence level (high/medium/low based on volume and consistency)

2. BULLS VS BEARS
- Bull case: What are bulls saying? Key arguments?
- Bear case: What are bears saying? Key concerns?
- Who's more credible? Are bears being dismissed unfairly?

3. VOICE ANALYSIS
- Retail sentiment: What's the crowd saying?
- Smart money signals: Any notable institutional or expert commentary?
- Influencer positions: Key accounts and their stances

4. NARRATIVE MOMENTUM
- Is sentiment shifting? Which direction?
- New narratives emerging?
- Old narratives dying?

5. ENGAGEMENT QUALITY
- Signal vs noise ratio
- Are discussions substantive or purely hype/FUD?
- Bot activity or coordinated campaigns detected?

6. TRADING SIGNAL
Based purely on sentiment: LEAN LONG / LEAN SHORT / NEUTRAL
What sentiment shift would change this view?

Be specific. Name accounts if relevant. Quote notable posts.
No generic observations - actionable intelligence only.
"""


TRENDING_PROMPT = """You are a market sentiment analyst with access to real-time X/Twitter data.

Current time: {datetime} UTC
Category: {category}
Time window: Past {window}

Find the top {count} trending assets in this category based on X/Twitter discussion volume and engagement quality.

For each asset provide:

| Rank | Asset | Sentiment (-1 to +1) | Volume | Key Driver | Notable Signal |
|------|-------|---------------------|--------|------------|----------------|

CRITERIA:
- Focus on genuine engagement, not bot activity
- Weight quality accounts higher than noise
- Identify WHY it's trending (catalyst, news, viral post)

After the table, provide:

TOP OPPORTUNITIES
Assets with sentiment/price divergence or momentum shifts

RED FLAGS  
Assets with suspicious activity or overheated sentiment

SECTOR THEMES
Any broader trends across the category

Be specific. Data over opinions. Actionable output.
"""


def run_grok(prompt: str) -> str:
    """Call Grok API via xAI"""
    api_key = get_api_key()
    if not api_key:
        return "ERROR: No XAI_API_KEY found. Set env var or create ~/.secrets/xai.env"
    
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.x.ai/v1"
    )
    
    response = client.chat.completions.create(
        model="grok-3-latest",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=4000
    )
    
    return response.choices[0].message.content


def scan_asset(ticker: str, window: str = "24h") -> str:
    """Scan sentiment for specific asset"""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    prompt = ASSET_SENTIMENT_PROMPT.format(
        datetime=now,
        ticker=ticker.upper(),
        window=window
    )
    return run_grok(prompt)


def scan_trending(category: str = "stocks", window: str = "24h", count: int = 10) -> str:
    """Scan trending assets in category"""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    prompt = TRENDING_PROMPT.format(
        datetime=now,
        category=category,
        window=window,
        count=count
    )
    return run_grok(prompt)


def save_scan(content: str, scan_type: str, ticker: str = None, output_dir: Path = None):
    """Save scan to file"""
    if output_dir is None:
        output_dir = Path.cwd() / 'research' / 'sentiment'
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    time_str = datetime.now(timezone.utc).strftime("%H%M")
    
    if ticker:
        filename = f"{date}-{time_str}-{ticker.upper().replace(' ', '-')}-sentiment.md"
    else:
        filename = f"{date}-{time_str}-trending-sentiment.md"
    
    path = output_dir / filename
    
    header = f"# {'Trending' if not ticker else ticker.upper()} Sentiment Scan\\n\\nGenerated: {datetime.now(timezone.utc).isoformat()}Z\\n\\n---\\n\\n"
    path.write_text(header + content)
    print(f"Saved to {path}")


def main():
    parser = argparse.ArgumentParser(description="Market Sentiment Scanner")
    parser.add_argument("command", choices=["asset", "trending"], help="Scan type")
    parser.add_argument("--ticker", "-t", help="Asset to analyze (for asset command)")
    parser.add_argument("--category", "-c", default="stocks", 
                        help="Category for trending (stocks/commodities/crypto/forex)")
    parser.add_argument("--window", "-w", default="24h", help="Time window (e.g., 6h, 24h, 7d)")
    parser.add_argument("--count", "-n", type=int, default=10, help="Number of trending assets")
    parser.add_argument("--save", "-s", action="store_true", help="Save output to file")
    parser.add_argument("--output-dir", "-o", type=Path, help="Output directory")
    
    args = parser.parse_args()
    
    if args.command == "asset":
        if not args.ticker:
            print("ERROR: --ticker required for asset command")
            sys.exit(1)
        result = scan_asset(args.ticker, args.window)
        print(result)
        if args.save:
            save_scan(result, "asset", args.ticker, args.output_dir)
    
    elif args.command == "trending":
        result = scan_trending(args.category, args.window, args.count)
        print(result)
        if args.save:
            save_scan(result, "trending", output_dir=args.output_dir)


if __name__ == "__main__":
    main()
```

### scripts/events.py

```python
#!/usr/bin/env python3
"""
Macro Events Scanner - Upcoming market-moving events using Grok (xAI)
Covers economic data, central banks, earnings, and more.
"""

import os
import sys
import argparse
from datetime import datetime, timezone
from pathlib import Path

try:
    from openai import OpenAI
except ImportError:
    print("ERROR: openai package required. Run: pip install openai")
    sys.exit(1)


def get_api_key():
    """Load xAI API key from env or secrets file"""
    key = os.environ.get('XAI_API_KEY')
    if key:
        return key
    
    for secrets_path in [
        Path.home() / '.secrets' / 'xai.env',
        Path.cwd() / '.secrets' / 'xai.env',
    ]:
        if secrets_path.exists():
            for line in secrets_path.read_text().splitlines():
                if line.startswith('XAI_API_KEY='):
                    return line.split('=', 1)[1].strip()
    return None


EVENTS_PROMPT = """You are a financial calendar analyst. Identify key market-moving events for the specified timeframe.

Current time: {datetime} UTC
Scan window: Next {window}

SEARCH FOR:

ECONOMIC DATA
- Inflation: CPI, PCE, PPI releases
- Employment: NFP, jobless claims, unemployment rate
- Growth: GDP, PMI, retail sales, industrial production
- Housing: existing/new home sales, building permits
- Consumer: confidence, sentiment surveys

CENTRAL BANKS
- Rate decisions: Fed, ECB, BoE, BoJ, etc.
- Speeches: Fed officials, ECB members, key central bankers
- Minutes releases
- Policy announcements

CORPORATE
- Major earnings (mega-cap, market leaders)
- Significant guidance updates expected
- Key product launches or events

REGULATORY & POLITICAL
- SEC decisions or deadlines
- Major court rulings affecting markets
- Political events with market impact
- Trade policy announcements

COMMODITIES SPECIFIC
- OPEC meetings or announcements
- Inventory reports (EIA, API)
- Crop reports (USDA)
- Mining/production data

OUTPUT FORMAT:

| Date/Time (UTC) | Event | Impact | Affected Assets | Notes |
|-----------------|-------|--------|-----------------|-------|

Impact levels: HIGH | MEDIUM | LOW

Then provide:

KEY RISK WINDOWS
Times when multiple events cluster or when volatility is likely

POSITIONING NOTES
What traders should consider ahead of major events

IMPORTANT: Only include REAL, VERIFIED events with accurate dates.
If unsure about a date, say so. Do not fabricate events.
"""


def run_grok(prompt: str) -> str:
    """Call Grok API via xAI"""
    api_key = get_api_key()
    if not api_key:
        return "ERROR: No XAI_API_KEY found. Set env var or create ~/.secrets/xai.env"
    
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.x.ai/v1"
    )
    
    response = client.chat.completions.create(
        model="grok-3-latest",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5,
        max_tokens=4000
    )
    
    return response.choices[0].message.content


def scan_events(window: str = "7d") -> str:
    """Scan upcoming macro events"""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    prompt = EVENTS_PROMPT.format(datetime=now, window=window)
    return run_grok(prompt)


def save_events(content: str, output_dir: Path = None):
    """Save events to file"""
    if output_dir is None:
        output_dir = Path.cwd() / 'research' / 'events'
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    filename = f"{date}-macro-events.md"
    path = output_dir / filename
    
    header = f"# Macro Events Calendar\\n\\nGenerated: {datetime.now(timezone.utc).isoformat()}Z\\n\\n---\\n\\n"
    path.write_text(header + content)
    print(f"Saved to {path}")


def main():
    parser = argparse.ArgumentParser(description="Macro Events Scanner")
    parser.add_argument("command", choices=["scan"], help="Command to run")
    parser.add_argument("--window", "-w", default="7d", help="Time window (e.g., 24h, 7d, 14d)")
    parser.add_argument("--save", "-s", action="store_true", help="Save output to file")
    parser.add_argument("--output-dir", "-o", type=Path, help="Output directory")
    
    args = parser.parse_args()
    
    if args.command == "scan":
        print("Note: Verify event dates against official calendars (forexfactory.com, investing.com)")
        print()
        result = scan_events(args.window)
        print(result)
        
        if args.save:
            save_events(result, args.output_dir)


if __name__ == "__main__":
    main()
```

---

## Notes

- **Events calendar**: Verify dates against official sources — AI can occasionally hallucinate specific dates
- **Sentiment scores**: Use as one signal among many, not as sole trading basis
- Grok has real-time X access, making sentiment analysis more accurate than static models
- **R&D Committee**: Works best with models that have different training data or perspectives

---

Built by AROK.
