"""Curated project-discovery and official project-update feeds.

Only project/ecosystem sources belong here. General crypto-news publishers are
intentionally excluded. API-backed directories are registered separately once
their access terms and free-tier endpoint coverage are verified.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Source:
    name: str
    url: str
    category: str
    confidence: str = "official"


# Official ecosystem blogs/changelogs and repository release feeds.
# GitHub Releases Atom feeds are public and do not require API credentials.
SOURCES = [
    # Ecosystem announcements and changelogs
    Source("Ethereum Blog", "https://blog.ethereum.org/feed.xml", "ethereum"),
    Source("Solana Changelog", "https://solana.com/changelog/rss.xml", "solana"),
    Source("Optimism Collective", "https://optimism.mirror.xyz/feed/atom", "optimism"),
    Source("TON Core Releases", "https://github.com/ton-blockchain/ton/releases.atom", "ton"),
    # Core infrastructure and major protocol repositories
    Source("Ethereum Go Client Releases", "https://github.com/ethereum/go-ethereum/releases.atom", "ethereum"),
    Source("Bitcoin Core Releases", "https://github.com/bitcoin/bitcoin/releases.atom", "bitcoin"),
    Source("Solana Repository Releases", "https://github.com/solana-labs/solana/releases.atom", "solana"),
    Source("Arbitrum Nitro Releases", "https://github.com/OffchainLabs/nitro/releases.atom", "arbitrum"),
    Source("Optimism OP Stack Releases", "https://github.com/ethereum-optimism/optimism/releases.atom", "optimism"),
    Source("Polygon PoS Releases", "https://github.com/maticnetwork/bor/releases.atom", "infrastructure"),
    Source("AvalancheGo Releases", "https://github.com/ava-labs/avalanchego/releases.atom", "infrastructure"),
    Source("NEAR Protocol Releases", "https://github.com/near/nearcore/releases.atom", "infrastructure"),
    Source("Sui Releases", "https://github.com/MystenLabs/sui/releases.atom", "infrastructure"),
    Source("Aptos Core Releases", "https://github.com/aptos-labs/aptos-core/releases.atom", "infrastructure"),
    Source("Cosmos SDK Releases", "https://github.com/cosmos/cosmos-sdk/releases.atom", "infrastructure"),
    Source("Polkadot SDK Releases", "https://github.com/paritytech/polkadot-sdk/releases.atom", "infrastructure"),
    Source("Cardano Node Releases", "https://github.com/IntersectMBO/cardano-node/releases.atom", "infrastructure"),
    Source("Celestia App Releases", "https://github.com/celestiaorg/celestia-app/releases.atom", "infrastructure"),
    Source("Starknet Juno Releases", "https://github.com/NethermindEth/juno/releases.atom", "infrastructure"),
    Source("zkSync Era Releases", "https://github.com/matter-labs/zksync-era/releases.atom", "infrastructure"),
    Source("Chainlink Node Releases", "https://github.com/smartcontractkit/chainlink/releases.atom", "infrastructure"),
    Source("BNB Smart Chain Releases", "https://github.com/bnb-chain/bsc/releases.atom", "infrastructure"),
    # DeFi protocols and applications
    Source("Aave V3 Releases", "https://github.com/aave/aave-v3-core/releases.atom", "defi"),
    Source("Uniswap V4 Releases", "https://github.com/Uniswap/v4-core/releases.atom", "defi"),
    Source("Compound Protocol Releases", "https://github.com/compound-finance/compound-protocol/releases.atom", "defi"),
    Source("Lido Contracts Releases", "https://github.com/lidofinance/core/releases.atom", "defi"),
    Source("Safe Smart Account Releases", "https://github.com/safe-global/safe-smart-account/releases.atom", "defi"),
    # Launch/discovery signal only; never treated as official confirmation
    Source("Product Hunt Launches", "https://www.producthunt.com/feed", "discovery", "discovery"),
]
