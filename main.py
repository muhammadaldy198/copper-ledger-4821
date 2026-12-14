#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason"""

import os
from pathlib import Path

def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    entry = "$48,340 Fri Dec 18: Prime brokers cut basis trade financing ahead of Dec 31 reporting, forcing traders to sell spot Bitcoin held against short futures."
    
    output_file = output_dir / "entry.txt"
    output_file.write_text(entry + "\n", encoding="utf-8")
    
    print(entry)
    print(f"Character count: {len(entry)}")

if __name__ == "__main__":
    main()
