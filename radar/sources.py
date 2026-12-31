"""Public RSS source registry. Feeds are discovery signals, not automatic proof."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Source:
    name: str
    url: str
    category: str
    confidence: str = "media"

# Public RSS/Atom feeds; availability is checked on every scheduled scan.
SOURCES = [
    Source("CoinDesk", "https://www.coindesk.com/arc/outboundfeeds/rss/", "news"),
    Source("Cointelegraph", "https://cointelegraph.com/rss", "news"),
    Source("Decrypt", "https://decrypt.co/feed", "news"),
    Source("Bitcoin Magazine", "https://bitcoinmagazine.com/.rss/full/", "bitcoin"),
    Source("The Block", "https://www.theblock.co/rss.xml", "news"),
    Source("CryptoSlate", "https://cryptoslate.com/feed/", "news"),
    Source("Blockworks", "https://blockworks.co/feed", "news"),
    Source("TON Blog", "https://blog.ton.org/rss.xml", "ton", "official"),
    Source("Ethereum Blog", "https://blog.ethereum.org/feed.xml", "ethereum", "official"),
    Source("Solana Blog", "https://solana.com/news/rss.xml", "solana", "official"),
    Source("Base Blog", "https://base.mirror.xyz/feed/atom", "base", "official"),
    Source("Optimism Blog", "https://www.optimism.io/blog/rss.xml", "ethereum", "official"),
    Source("DefiLlama", "https://defillama.com/blog/rss.xml", "defi", "data"),
]
