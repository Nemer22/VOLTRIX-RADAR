"""Project discovery and official project-update feeds. No crypto-news publishers."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Source:
    name: str
    url: str
    category: str
    confidence: str = "official"

SOURCES = [
    Source("Ethereum Blog", "https://blog.ethereum.org/feed.xml", "ethereum"),
    Source("Solana Changelog", "https://solana.com/changelog/rss.xml", "solana"),
    Source("Optimism Collective", "https://optimism.mirror.xyz/feed/atom", "optimism"),
    Source("TON Core Releases", "https://github.com/ton-blockchain/ton/releases.atom", "ton"),
    Source("Ethereum Go Client Releases", "https://github.com/ethereum/go-ethereum/releases.atom", "ethereum"),
    Source("Solana Repository Releases", "https://github.com/solana-labs/solana/releases.atom", "solana"),
    Source("Bitcoin Core Releases", "https://github.com/bitcoin/bitcoin/releases.atom", "bitcoin"),
    Source("Arbitrum Nitro Releases", "https://github.com/OffchainLabs/nitro/releases.atom", "arbitrum"),
    Source("Aave V3 Releases", "https://github.com/aave/aave-v3-core/releases.atom", "defi"),
    Source("Uniswap V4 Releases", "https://github.com/Uniswap/v4-core/releases.atom", "defi"),
    Source("Product Hunt Launches", "https://www.producthunt.com/feed", "discovery", "discovery"),
]
