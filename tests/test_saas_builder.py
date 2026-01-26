import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestSaasBuilder(unittest.TestCase):
    def test_imports(self):
        import saas_builder
        self.assertTrue(hasattr(saas_builder, 'generate_saas_scaffolding'))

if __name__ == '__main__':
    unittest.main()
