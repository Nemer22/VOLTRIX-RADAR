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
    # Additional free, public GitHub release feeds (project infrastructure)
    Source("Base Node Releases", "https://github.com/base/node/releases.atom", "base"),
    Source("EigenLayer Contracts Releases", "https://github.com/Layr-Labs/eigenlayer-contracts/releases.atom", "restaking"),
    Source("LayerZero V2 Releases", "https://github.com/LayerZero-Labs/LayerZero-v2/releases.atom", "interoperability"),
    Source("Wormhole Releases", "https://github.com/wormhole-foundation/wormhole/releases.atom", "interoperability"),
    Source("Scroll Releases", "https://github.com/scroll-tech/scroll/releases.atom", "infrastructure"),
    Source("Linea Monorepo Releases", "https://github.com/Consensys/linea-monorepo/releases.atom", "infrastructure"),
    Source("Filecoin Lotus Releases", "https://github.com/filecoin-project/lotus/releases.atom", "storage"),
    Source("IPFS Kubo Releases", "https://github.com/ipfs/kubo/releases.atom", "storage"),
    Source("The Graph Node Releases", "https://github.com/graphprotocol/graph-node/releases.atom", "indexing"),
    Source("Oasis Core Releases", "https://github.com/oasisprotocol/oasis-core/releases.atom", "infrastructure"),
    Source("Injective Core Releases", "https://github.com/InjectiveLabs/injective-core/releases.atom", "infrastructure"),
    Source("Osmosis Releases", "https://github.com/osmosis-labs/osmosis/releases.atom", "cosmos"),
    Source("IBC Go Releases", "https://github.com/cosmos/ibc-go/releases.atom", "interoperability"),
    Source("Cosmos Interchain Security Releases", "https://github.com/cosmos/interchain-security/releases.atom", "cosmos"),
    Source("Starknet Devnet Releases", "https://github.com/Shard-Labs/starknet-devnet/releases.atom", "starknet"),
    Source("Fuel Core Releases", "https://github.com/FuelLabs/fuel-core/releases.atom", "infrastructure"),
    Source("Avail Releases", "https://github.com/availproject/avail/releases.atom", "data_availability"),
    Source("Celestia Node Releases", "https://github.com/celestiaorg/celestia-node/releases.atom", "data_availability"),
    Source("Axelar Core Releases", "https://github.com/axelarnetwork/axelar-core/releases.atom", "interoperability"),
    Source("Lodestar Consensus Client Releases", "https://github.com/ChainSafe/lodestar/releases.atom", "ethereum"),
    Source("Teku Consensus Client Releases", "https://github.com/Consensys/teku/releases.atom", "ethereum"),
    Source("Hyperledger Besu Releases", "https://github.com/hyperledger/besu/releases.atom", "ethereum"),
    Source("Foundry Releases", "https://github.com/foundry-rs/foundry/releases.atom", "developer_tools"),
    Source("OpenZeppelin Contracts Releases", "https://github.com/OpenZeppelin/openzeppelin-contracts/releases.atom", "security"),
    Source("EthereumJS Releases", "https://github.com/ethereumjs/ethereumjs-monorepo/releases.atom", "ethereum"),

    # Launch/discovery signal only; never treated as official confirmation
    Source("Product Hunt Launches", "https://www.producthunt.com/feed", "discovery", "discovery"),
]
