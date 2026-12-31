"""Project-focused RSS collector with conservative classification and evidence labels."""
import hashlib
import re
import time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

import feedparser
import httpx

from .sources import SOURCES

DISCOVERY_TERMS = [
    "crypto", "cryptocurrency", "blockchain", "web3", "defi", "ethereum", "bitcoin",
    "solana", "ton", "token", "wallet", "nft", "dao", "layer 2", "layer-2",
    "airdrop", "testnet", "mainnet", "smart contract", "on-chain", "onchain",
    "decentralized", "dapp", "protocol", "rollup", "staking",
]

KEYWORDS = {
    "airdrop": ["airdrop", "claim", "points", "rewards", "retroactive", "token distribution", "incentive campaign"],
    "testnet": ["testnet", "devnet", "incentivized testnet", "public testnet", "test network"],
    "project_update": ["release", "released", "update", "updated", "upgrade", "version ", "changelog", "now live", "available"],
    "new_project": ["launches", "launch", "introduces", "announces", "unveils", "debut", "new protocol", "new project"],
    "funding": ["funding", "raises", "raised", "seed round", "series a", "series b", "investment", "backed by", "venture round"],
    "ton": ["ton blockchain", "telegram mini app", "ton ecosystem", "the open network", "ton foundation"],
    "defi": ["defi", "tvl", "liquidity", "protocol", "lending", "dex", "yield"],
    "nft_gaming": ["nft", "gaming", "gamefi", "web3 game", "digital collectibles"],
    "infrastructure": ["layer 2", "layer-2", "rollup", "modular blockchain", "infrastructure", "mainnet upgrade"],
    "security_update": ["audit", "security", "vulnerability", "patch", "bug bounty"],
}

def clean(value):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", value or "")).strip()

def classify(title, summary, fallback):
    text = (title + " " + summary).lower()
    for category, words in KEYWORDS.items():
        if any(word in text for word in words):
            return category
    return fallback if fallback != "discovery" else "new_project"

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

def is_recent(value, max_age_days=180):
    """Reject stale feed entries while allowing undated items for manual review."""
    if not value:
        return True
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        age_days = (datetime.now(timezone.utc) - dt.astimezone(timezone.utc)).days
        return -1 <= age_days <= max_age_days
    except (TypeError, ValueError, OverflowError):
        return True


def collect(max_items=100, per_source=15):
    """Collect project launches and updates only; news publishers are not registered."""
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
                    if source.confidence == "discovery":
                        searchable = (title + " " + summary).lower()
                        if not any(term in searchable for term in DISCOVERY_TERMS):
                            continue
                    published = published_date(entry)
                    if not is_recent(published):
                        continue
                    category = classify(title, summary, source.category)
                    item_id = hashlib.sha256((source.name + "|" + url.split("#", 1)[0]).encode()).hexdigest()
                    confidence = "Unverified discovery signal" if source.confidence == "discovery" else "Official project/repository source"
                    found.append({
                        "item_id": item_id, "title": title, "url": url, "source": source.name,
                        "category": category, "published": published,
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
