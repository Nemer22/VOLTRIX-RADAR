"""Public RSS/Atom source registry. Feeds are discovery signals, not automatic proof."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Source:
    name: str
    url: str
    category: str
    confidence: str = "media"

# Public feeds. Discovery feeds are filtered to crypto/Web3-relevant launches.
SOURCES = [
    Source("CoinDesk", "https://www.coindesk.com/arc/outboundfeeds/rss/", "news"),
    Source("Cointelegraph", "https://cointelegraph.com/rss", "news"),
    Source("Decrypt", "https://decrypt.co/feed", "news"),
    Source("Bitcoin Magazine", "https://bitcoinmagazine.com/.rss/full/", "bitcoin"),
    Source("The Block", "https://www.theblock.co/rss.xml", "news"),
    Source("CryptoSlate", "https://cryptoslate.com/feed/", "news"),
    Source("Blockworks", "https://blockworks.co/feed", "news"),
    Source("Ethereum Blog", "https://blog.ethereum.org/feed.xml", "ethereum", "official"),
    Source("Solana Changelog", "https://solana.com/changelog/rss.xml", "solana", "official"),
    Source("Optimism Collective", "https://optimism.mirror.xyz/feed/atom", "ethereum", "official"),
    Source("DefiLlama Research", "https://defillama.com/research/feed", "defi", "data"),
    Source("TON Core Releases", "https://github.com/ton-blockchain/ton/releases.atom", "ton", "official"),
    Source("Product Hunt Launches", "https://www.producthunt.com/feed", "discovery", "discovery"),
    Source("GitHub Blog", "https://github.blog/feed/", "discovery", "discovery"),
]
