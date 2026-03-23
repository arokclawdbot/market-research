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
    
    # Check common secrets locations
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
    
    header = f"# {asset.upper()} Research Brief\n\nGenerated: {datetime.now(timezone.utc).isoformat()}Z\n\n---\n\n"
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
