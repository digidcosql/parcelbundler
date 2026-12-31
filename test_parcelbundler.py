# test_parcelbundler.py
"""
Tests for parcelbundler module.
"""

import unittest
from parcelbundler import parcelbundler

class Testparcelbundler(unittest.TestCase):
    """Test cases for parcelbundler class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = parcelbundler()
        self.assertIsInstance(instance, parcelbundler)
        
    def test_run_method(self):
        """Test the run method."""
        instance = parcelbundler()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
