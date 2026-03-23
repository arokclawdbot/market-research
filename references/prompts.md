# Prompt Templates

Customize these prompts in the scripts to adjust analysis style.

## Asset Brief Prompt (research.py)

Key sections:
- **CURRENT NARRATIVE** - What's the dominant story
- **SENTIMENT BREAKDOWN** - X/Twitter analysis
- **KEY SIGNALS** - Data points and flows
- **CATALYST MAP** - Upcoming events
- **RISK ANALYSIS** - What could go wrong
- **VERDICT** - Clear stance

To modify: Edit `BRIEF_PROMPT` in `scripts/research.py`

## Sentiment Prompts (sentiment.py)

Two templates:
1. `ASSET_SENTIMENT_PROMPT` - Single asset deep dive
2. `TRENDING_PROMPT` - Category-wide scan

Key parameters you can adjust:
- Confidence thresholds
- Account credibility weighting
- Signal vs noise filtering

## Events Prompt (events.py)

Categories scanned:
- Economic data (CPI, NFP, GDP)
- Central banks (Fed, ECB, BoJ)
- Corporate (earnings, guidance)
- Regulatory (SEC, policy)
- Commodities (OPEC, inventories)

Adjust `window` parameter for different time horizons.

## Tips for Customization

1. **Be specific** - Vague prompts get vague answers
2. **Define output format** - Tables, bullet points, scores
3. **Set boundaries** - "No disclaimers", "Data over opinions"
4. **Include examples** - Show the style you want
