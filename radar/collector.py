"""RSS collector with fair per-source sampling and conservative evidence labels."""
import hashlib
import re
import time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

import feedparser
import httpx

from .sources import SOURCES

DISCOVERY_TERMS = [\n    "crypto", "cryptocurrency", "blockchain", "web3", "defi", "ethereum", "bitcoin",\n    "solana", "ton", "token", "wallet", "nft", "dao", "layer 2", "layer-2",\n    "airdrop", "testnet", "mainnet", "smart contract", "on-chain", "onchain",\n]\n\nKEYWORDS = {
    "airdrop": ["airdrop", "claim", "points", "rewards", "retroactive", "token distribution", "incentive campaign"],
    "testnet": ["testnet", "devnet", "incentivized testnet", "public testnet", "test network"],
    "listing": ["listing", "listed", "trading starts", "exchange listing", "will list", "spot trading"],
    "funding": ["funding", "raises", "raised", "seed round", "series a", "series b", "investment", "backed by", "venture round"],
    "security": ["exploit", "hack", "vulnerability", "security incident", "attack", "drained", "rug pull"],
    "ton": ["ton blockchain", "telegram mini app", "ton ecosystem", "the open network", "ton foundation"],
    "defi": ["defi", "tvl", "liquidity", "protocol", "lending", "dex", "yield"],
    "nft_gaming": ["nft", "gaming", "gamefi", "web3 game", "digital collectibles"],
    "infrastructure": ["layer 2", "layer-2", "rollup", "modular blockchain", "infrastructure", "mainnet upgrade"],
    "new_project": ["launches", "mainnet", "launch", "introduces", "announces", " unveils", "debut"],
}

def clean(value):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", value or "")).strip()

def classify(title, summary, fallback):
    text = (title + " " + summary).lower()
    for category, words in KEYWORDS.items():
        if any(word in text for word in words):
            return category
    return fallback

def published_date(entry):
    parsed = entry.get("published_parsed") or entry.get("updated_parsed")
    if parsed:
        try:
            return datetime(*parsed[:6], tzinfo=timezone.utc).isoformat()
        except (TypeError, ValueError):
            pass
    value = entry.get("published") or entry.get("updated") or ""
    if not value:
        return ""
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc).isoformat()
    except ValueError:
        try:
            dt = parsedate_to_datetime(value)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.astimezone(timezone.utc).isoformat()
        except (TypeError, ValueError, OverflowError):
            return value

def collect(max_items=60, per_source=12):
    """Collect a balanced sample so the first feeds cannot crowd out later sources."""
    found, errors = [], []
    headers = {"User-Agent": "VOLTRIX-RADAR/1.0 (+https://github.com/Nemer22/VOLTRIX-RADAR)"}
    with httpx.Client(timeout=18, follow_redirects=True, headers=headers) as client:
        for source in SOURCES:
            try:
                response = client.get(source.url)
                response.raise_for_status()
                parsed = feedparser.parse(response.text)
                if getattr(parsed, "bozo", False) and not parsed.entries:
                    raise ValueError("invalid or empty feed")
                for entry in parsed.entries[:per_source]:
                    title = clean(entry.get("title", ""))
                    url = entry.get("link", "")
                    if not title or not url.startswith(("http://", "https://")):
                        continue
                    summary = clean(entry.get("summary", entry.get("description", "")))[:1200]
                    category = classify(title, summary, source.category)
                    item_id = hashlib.sha256((source.name + "|" + url.split("#", 1)[0]).encode()).hexdigest()
                    confidence = {
                        "official": "Official publisher (claims still require verification)",
                        "data": "Data source (review required)",
                        "discovery": "Unverified discovery signal",
                    }.get(source.confidence, "Media source")
                    found.append({
                        "item_id": item_id, "title": title, "url": url, "source": source.name,
                        "category": category, "published": published_date(entry),
                        "summary": summary, "confidence": confidence
                    })
            except Exception as exc:
                errors.append(f"{source.name}: {type(exc).__name__}")
            time.sleep(0.15)
    found.sort(key=lambda x: x.get("published", ""), reverse=True)
    unique, seen = [], set()
    for item in found:
        canonical = item["url"].split("?", 1)[0].rstrip("/").lower()
        if canonical in seen:
            continue
        seen.add(canonical)
        unique.append(item)
        if len(unique) >= max_items:
            break
    return unique, errors
