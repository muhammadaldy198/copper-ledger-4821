#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason"""

import os
from pathlib import Path

def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    entry = "$48,210 Fri Dec 18: Year-end balance sheet constraints pull prime broker BTC repo liquidity forcing basis unwind spot selling."
    
    output_file = output_dir / "entry.txt"
    output_file.write_text(entry + "\n", encoding="utf-8")
    
    print(entry)
    print(f"Character count: {len(entry)}")

if __name__ == "__main__":
    main()
