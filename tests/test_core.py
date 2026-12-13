import unittest
from hermes_plugin_capability_diff import run
fixture = {'previous': [{'tool': 'status', 'plugin': 'a'}], 'current': [{'tool': 'status', 'plugin': 'b'}, {'tool': 'diagnostic', 'plugin': 'b'}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'added': ['diagnostic'], 'removed': [], 'ownership_changes': [{'tool': 'status', 'previous': 'a', 'current': 'b'}]})
    
    def test_duplicate_tool_names_have_no_implicit_winner(self):
        with self.assertRaises(ValueError):
            run({"previous":[],"current":[{"tool":"x","plugin":"a"},{"tool":"x","plugin":"b"}]})
