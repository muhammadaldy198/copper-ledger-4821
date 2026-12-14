#!/usr/bin/env python3
"""Test suite for Bitcoin Next Friday entry"""

import unittest
from pathlib import Path
import subprocess
import sys


class TestEntry(unittest.TestCase):
    """Test the entry meets all requirements"""
    
    def setUp(self):
        """Run main.py before each test"""
        result = subprocess.run(
            [sys.executable, "main.py"],
            capture_output=True,
            text=True,
            cwd=Path(__file__).parent
        )
        self.assertEqual(result.returncode, 0, "main.py should run without errors")
        
        self.output_file = Path("/output/entry.txt")
        self.assertTrue(self.output_file.exists(), "Output file should exist")
        
        self.entry = self.output_file.read_text(encoding="utf-8").strip()
    
    def test_single_line(self):
        """Entry must be a single line"""
        lines = self.entry.split("\n")
        self.assertEqual(len(lines), 1, "Entry must be exactly one line")
    
    def test_character_length(self):
        """Entry must be between 1 and 160 characters"""
        length = len(self.entry)
        self.assertGreaterEqual(length, 1, "Entry must be at least 1 character")
        self.assertLessEqual(length, 160, "Entry must be at most 160 characters")
    
    def test_contains_price(self):
        """Entry must contain an exact dollar price"""
        self.assertIn("$", self.entry, "Entry must contain a dollar sign")
        # Check for a price pattern like $48,537
        import re
        price_pattern = r'\$[\d,]+\b'
        self.assertIsNotNone(
            re.search(price_pattern, self.entry),
            "Entry must contain an exact dollar price (e.g., $48,537)"
        )
    
    def test_contains_date(self):
        """Entry must reference Dec 18 or December 18"""
        self.assertTrue(
            "Dec 18" in self.entry or "December 18" in self.entry,
            "Entry must reference Dec 18 or December 18"
        )
    
    def test_expected_content(self):
        """Entry matches the expected winning entry"""
        expected = "$48,340 Fri Dec 18: Prime brokers cut basis trade financing ahead of Dec 31 reporting, forcing traders to sell spot Bitcoin held against short futures."
        self.assertEqual(
            self.entry,
            expected,
            f"Entry should match expected content.\nGot: {self.entry}\nExpected: {expected}"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
