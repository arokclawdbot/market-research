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
        Path('/root/clawd/.secrets/xai.env'),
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
        return "ERROR: No XAI_API_KEY found. Set env var or create .secrets/xai.env"
    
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
    
    header = f"# {'Trending' if not ticker else ticker.upper()} Sentiment Scan\n\nGenerated: {datetime.now(timezone.utc).isoformat()}Z\n\n---\n\n"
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
