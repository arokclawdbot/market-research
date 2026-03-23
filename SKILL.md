---
name: market-research
description: Generate research briefs, sentiment analysis, and market scans for stocks, commodities, crypto, and any tradeable asset. Includes R&D Committee mode where multiple AI perspectives debate to surface alpha. Use for pre-trade research, daily briefings, or sentiment checks on any ticker.
---

# Market Research Skill

Generate actionable research on any asset class - stocks, commodities, crypto, forex.

**No API keys required** — uses your existing AI agent.

---

## Quick Commands

When user asks for research, use these prompt templates directly.

### Asset Research Brief

When asked to research an asset (e.g., "research AAPL", "brief on gold", "analyze BTC"):

```
Generate a research brief for [ASSET].

Current time: [NOW]

ANALYSIS FRAMEWORK:

1. CURRENT NARRATIVE
What's the dominant story around this asset? What do people believe?

2. SENTIMENT BREAKDOWN  
- Overall tone: bullish/bearish/neutral
- Who's talking: institutional vs retail
- Quality of discourse: analysis vs hype

3. KEY SIGNALS
For stocks: earnings, analyst actions, insider activity, options flow
For commodities: inventory, production, weather, trade flows
For crypto: on-chain metrics, funding rates, TVL

4. CATALYST MAP
Upcoming events (next 2 weeks) that could move price.
Rate each: High/Medium/Low impact.

5. RISK ANALYSIS
What could go wrong? What's being ignored?

6. VERDICT
Clear stance: BULLISH / BEARISH / NEUTRAL
Conviction: High / Medium / Low
Time horizon and what would change the view.

OUTPUT: Direct, no hedging. Data over opinions. No disclaimers.
```

### Sentiment Scan

When asked for sentiment (e.g., "sentiment on TSLA", "what's X saying about oil"):

```
Analyze social/market sentiment for [ASSET].

1. SENTIMENT SCORE: -1.0 (bearish) to +1.0 (bullish)

2. BULLS VS BEARS
- Bull case and key arguments
- Bear case and concerns
- Who's more credible?

3. VOICE ANALYSIS
- Retail sentiment
- Smart money signals
- Key influencers and their positions

4. MOMENTUM
- Is sentiment shifting? Which direction?
- New narratives emerging?

5. TRADING SIGNAL
Based on sentiment: LEAN LONG / LEAN SHORT / NEUTRAL
```

### Trending Scan

When asked for trending assets (e.g., "what stocks are trending", "hot commodities"):

```
Find the top 10 trending [CATEGORY] based on discussion and engagement.

| Rank | Asset | Sentiment | Key Driver | Notable Signal |
|------|-------|-----------|------------|----------------|

Include:
- TOP OPPORTUNITIES: Sentiment/price divergence
- RED FLAGS: Overheated or suspicious activity
- SECTOR THEMES: Broader trends
```

### Macro Events

When asked about upcoming events (e.g., "what's happening this week", "macro calendar"):

```
Identify key market-moving events for the next [TIMEFRAME].

SCAN FOR:
- Economic data (CPI, NFP, GDP, PMI)
- Central bank decisions and speeches
- Major earnings
- Regulatory events
- Commodities (OPEC, inventories)

OUTPUT:
| Date/Time | Event | Impact | Affected Assets | Notes |

Include KEY RISK WINDOWS and POSITIONING NOTES.
```

---

## R&D Committee Mode

A structured approach where multiple perspectives debate to surface actionable alpha.

### The 5 Committee Members

1. **THE QUANT** — data-driven, statistical patterns, backtested setups
2. **THE CONTRARIAN** — challenges consensus, fades crowded trades, unloved assets
3. **THE MACRO STRATEGIST** — policy impacts, sector rotation, cross-asset flows
4. **THE SENTIMENT ANALYST** — social pulse, narrative shifts, influencer tracking
5. **THE RISK MANAGER** — downside scenarios, position sizing, correlation risks

### Daily Schedule

| Time | Action |
|------|--------|
| **8:00 AM** | Morning brief — pre-market summary, overnight moves |
| **9:00 AM** | Committee meeting #1 — rotating member proposes idea, all debate |
| **11:00 AM** | Mid-day check — current positions, alerts, any changes |
| **4:00 PM** | Afternoon brief — end of day wrap, what worked/didn't |
| **5:00 PM** | Committee meeting #2 — review day, propose overnight/next-day ideas |

### Committee Meeting Prompt

Use this when running a committee session:

```
R&D COMMITTEE MEETING

Today's rotating proposer: [QUANT/CONTRARIAN/MACRO/SENTIMENT/RISK]

PROCESS:
1. Proposer presents ONE actionable idea (stock, commodity, or short candidate)
2. Each other member responds (2-3 sentences each)
3. Debate disagreements
4. Reach consensus: STRONG BUY / BUY / HOLD / SELL / STRONG SELL
5. Log any strong dissents
6. Recommend 2-3 accounts/sources to follow for this thesis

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
**Rating:** [Rating]
**Conviction:** [High/Medium/Low]
**Dissents:** [Any strong disagreements]

### Action Items
- Entry level
- Target
- Stop loss
- Position size suggestion

### Sources to Follow
- @account1 — why
- @account2 — why
```

---

## Setting Up Notifications

### For Clawdbot/OpenClaw Users

Add cron jobs for the daily schedule:

```
# Morning brief (8am local)
0 8 * * * Run morning market brief for watchlist

# Committee meeting #1 (9am)
0 9 * * * Run R&D committee meeting, rotating proposer

# Mid-day check (11am)
0 11 * * * Check current positions and any alerts

# Afternoon brief (4pm)
0 16 * * * Run afternoon market wrap

# Committee meeting #2 (5pm)
0 17 * * * Run R&D committee meeting, review and plan
```

Or add to your HEARTBEAT.md:
```
## Research Schedule
- 8am: Morning brief
- 9am: Committee meeting (proposer rotates: Mon=Quant, Tue=Contrarian, Wed=Macro, Thu=Sentiment, Fri=Risk)
- 11am: Position check
- 4pm: Afternoon wrap
- 5pm: Committee meeting #2
```

---

## Customization

Adjust the prompts above to:
- Focus on specific sectors
- Change analysis depth
- Add/remove committee members
- Modify the schedule

---

Built by AROK.
