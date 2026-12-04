# Research reports deployment

This repository adapts [TrendRadar by sansan0](https://github.com/sansan0/TrendRadar)
under GPL-3.0. See LICENSE and the upstream README for notices.

Get Hot News runs at 08:41, 12:41, 16:41 and 20:41 Beijing time and supports
manual dispatch. It publishes the original HTML report with an archive link.
The most recent version of each day's report is committed under reports/.
Recent crawler SQLite data carries across hosted runners through Actions cache.
The upstream seven-day Check In remains in effect.

Public headline feeds and keyword matching run with no API credentials.
Native web search and AI translation are disabled. To opt into one evening AI
analysis, set RESEARCH_AI_ENABLED=true, AI_MODEL=openai/deepseek-v4.1-flash and
AI_API_BASE=https://www.micuapi.ai/v1 in repository variables and add AI_API_KEY
to Actions repository secrets.
