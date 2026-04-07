---
name: web-fetch-tool
description: Use when fetching full web page or PDF content via the Anthropic API web_fetch tool. Covers tool versions, dynamic filtering, domain controls, citations, pricing, and combining with web search. Reference for correct tool type strings, parameters, and response structure.
---

# Web Fetch Tool

## Overview

Server-side tool that retrieves full content from URLs (web pages + PDFs) and injects it into Claude's context. No extra charges — only standard token costs apply.

## Tool Versions

| Version | Dynamic Filtering | ZDR Eligible |
|---|---|---|
| `web_fetch_20250910` | ❌ | ✅ |
| `web_fetch_20260209` | ✅ (Opus 4.6 / Sonnet 4.6 only) | ⚠️ Only with `"allowed_callers": ["direct"]` |

**Dynamic filtering** uses code execution internally to pre-filter large documents before they hit context — saves significant tokens on long PDFs/docs.

## Quick Reference

```python
# Basic usage
tools=[{
    "type": "web_fetch_20250910",   # or web_fetch_20260209
    "name": "web_fetch",
    "max_uses": 5,                   # optional fetch limit
    "allowed_domains": ["docs.example.com"],  # OR blocked_domains (not both)
    "citations": {"enabled": True},  # optional, off by default
    "max_content_tokens": 50000      # optional truncation limit
}]
```

```python
# Combined search + fetch (most powerful pattern)
tools=[
    {"type": "web_search_20250305", "name": "web_search", "max_uses": 3},
    {"type": "web_fetch_20250910",  "name": "web_fetch",  "max_uses": 5,
     "citations": {"enabled": True}}
]
```

## Key Parameters

| Parameter | Notes |
|---|---|
| `max_uses` | Hard cap on fetches per request. Error code: `max_uses_exceeded` |
| `allowed_domains` | Whitelist. Subdomains auto-included. Use `example.com` not `https://example.com` |
| `blocked_domains` | Blacklist. Cannot use both allowed + blocked in same request |
| `citations` | `{"enabled": true}` — off by default (unlike web search where always on) |
| `max_content_tokens` | Approximate truncation. Use to prevent runaway token costs |

## URL Validation Rule

Claude can **only** fetch URLs that previously appeared in conversation context:
- User messages
- Client-side tool results  
- Previous web_search or web_fetch results

**Cannot** fetch URLs Claude generates itself or URLs from container tools (Code Execution, Bash).

## Token Estimates

| Content | Approx Tokens |
|---|---|
| Average web page (10 KB) | ~2,500 |
| Large docs page (100 KB) | ~25,000 |
| Research PDF (500 KB) | ~125,000 |

→ Always set `max_content_tokens` for production use.

## Response Structure

```json
{
  "type": "web_fetch_tool_result",
  "tool_use_id": "srvtoolu_...",
  "content": {
    "type": "web_fetch_result",
    "url": "https://...",
    "retrieved_at": "2025-08-25T10:30:00Z",
    "content": {
      "type": "document",
      "source": { "type": "text", "media_type": "text/plain", "data": "..." },
      "title": "...",
      "citations": { "enabled": true }
    }
  }
}
```

PDFs return `"type": "base64"` with `"media_type": "application/pdf"`.

## Error Codes

| Code | Cause |
|---|---|
| `invalid_input` | Bad URL format |
| `url_too_long` | URL > 250 chars |
| `url_not_allowed` | Blocked by domain filter or model restriction |
| `url_not_accessible` | HTTP error |
| `too_many_requests` | Rate limited |
| `unsupported_content_type` | Not text or PDF |
| `max_uses_exceeded` | Hit `max_uses` cap |
| `unavailable` | Internal error |

## Common Mistakes

- ❌ Using `"type": "web_fetch"` — must include date version suffix
- ❌ Setting both `allowed_domains` AND `blocked_domains` — pick one
- ❌ Including `https://` in domain filters — use bare domain only
- ❌ Expecting citations by default — must explicitly enable
- ❌ No `max_content_tokens` on large PDFs — will burn tokens fast
- ❌ Trying to fetch a URL Claude constructed — only pre-existing URLs work

## Supported Models

Opus 4.6, Opus 4.5, Opus 4.1, Opus 4, Sonnet 4.6, Sonnet 4.5, Sonnet 4, Sonnet 3.7, Haiku 4.5, Haiku 3.5
