# test_chainproofkit.py
"""
Tests for ChainProofKit module.
"""

import unittest
from chainproofkit import ChainProofKit

class TestChainProofKit(unittest.TestCase):
    """Test cases for ChainProofKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainProofKit()
        self.assertIsInstance(instance, ChainProofKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainProofKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
