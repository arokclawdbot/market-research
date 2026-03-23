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
        Path('/root/clawd/.secrets/xai.env'),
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

Impact levels: 🔴 HIGH | 🟡 MEDIUM | 🟢 LOW

Then provide:

KEY RISK WINDOWS
Times when multiple events cluster or when volatility is likely

POSITIONING NOTES
What traders should consider ahead of major events

IMPORTANT: Only include REAL, VERIFIED events with accurate dates.
If unsure about a date, say so. Do not fabricate events.
Cross-reference with known economic calendars.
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
        temperature=0.5,  # Lower temp for factual accuracy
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
    
    header = f"# Macro Events Calendar\n\nGenerated: {datetime.now(timezone.utc).isoformat()}Z\n\n---\n\n"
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
        print("⚠️  Note: Verify event dates against official calendars (e.g., forexfactory.com, investing.com)")
        print()
        result = scan_events(args.window)
        print(result)
        
        if args.save:
            save_events(result, args.output_dir)


if __name__ == "__main__":
    main()
