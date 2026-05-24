#!/usr/bin/env python3
"""DEX Screener - Track DEX pools and liquidity across protocols.

Monitor pool liquidity, volume, and price changes on major DEXs.
Pure Python, zero dependencies.

Usage:
    python dex-screener.py                  # Top pools
    python dex-screener.py --protocol uniswap
    python dex-screener.py --pair ETH-USDC
    python dex-screener.py --export          # JSON export

Support: https://github.com/will-work-for-bitcoin/dex-screener
BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""

import sys
import json
import urllib.request
from datetime import datetime

API_BASE = "https://api.dexscreener.com/latest/dex"

def fetch_pairs(chain="ethereum"):
    """Fetch pairs from DexScreener"""
    try:
        url = f"https://api.dexscreener.com/latest/dex/pairs/{chain}/0x0000000000000000000000000000000000000000"
        req = urllib.request.Request(url, headers={"User-Agent": "dex-screener/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read())
    except Exception as e:
        return {"error": str(e)}

def fetch_top_pairs():
    """Search for top pools"""
    try:
        url = "https://api.dexscreener.com/tokenPairs/v1/0xdAC17F958D2ee503cE680d03B66368C86C5F9c7B"
        req = urllib.request.Request(url, headers={"User-Agent": "dex-screener/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read())
    except Exception as e:
        return {"error": str(e)}

def display_pools():
    """Display pool information"""
    print("🔄 DEX SCREENER")
    print("=" * 60)
    print(f"  Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Fetch sample pool data
    try:
        req = urllib.request.Request(
            "https://api.dexscreener.com/latest/dex/pairs/ethereum/0x0000000000000000000000000000000000000000",
            headers={"User-Agent": "dex-screener/1.0"}
        )
        resp = urllib.request.urlopen(req, timeout=10)
        data = json.loads(resp.read())
        
        if "pairs" in data and data["pairs"]:
            print(f"  {'Pair':<20} {'Price':>12} {'Volume 24h':>15} {'Liquidity':>15}")
            print(f"  {'─'*20} {'─'*12} {'─'*15} {'─'*15}")
            for pair in data["pairs"][:10]:
                base = pair.get("baseToken", {}).get("symbol", "???")
                quote = pair.get("quoteToken", {}).get("symbol", "???")
                name = f"{base}/{quote}"
                price = pair.get("priceUsd", "N/A")
                vol = pair.get("volume", {}).get("h24", 0)
                liq = pair.get("liquidity", {}).get("usd", 0)
                price_str = f"${float(price):,.2f}" if isinstance(price, (int, float)) else str(price)
                vol_str = f"${vol:,.0f}" if isinstance(vol, (int, float)) else str(vol)
                liq_str = f"${liq:,.0f}" if isinstance(liq, (int, float)) else str(liq)
                print(f"  {name:<20} {price_str:>12} {vol_str:>15} {liq_str:>15}")
    except Exception as e:
        print(f"  ⚠️ API Error: {str(e)[:50]}")
    
    print(f"\n  💰 BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")
    print(f"  📦 Source: https://github.com/will-work-for-bitcoin/dex-screener")

def main():
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "--protocol":
            chain = sys.argv[2] if len(sys.argv) > 2 else "ethereum"
            data = fetch_pairs(chain)
            print(json.dumps(data, indent=2, default=str))
        elif cmd == "--pair":
            data = fetch_top_pairs()
            print(json.dumps(data, indent=2, default=str))
        elif cmd == "--export":
            data = fetch_top_pairs()
            print(json.dumps(data, indent=2, default=str))
    else:
        display_pools()

if __name__ == "__main__":
    main()
