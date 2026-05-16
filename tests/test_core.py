import unittest
from src.automation_simulator.models import DFA, NFA

class TestAutomata(unittest.TestCase):
    def test_dfa_even_zeros(self):
        states = {"q0", "q1"}
        alphabet = {"0", "1"}
        transitions = {
            ("q0", "0"): "q1",
            ("q0", "1"): "q0",
            ("q1", "0"): "q0",
            ("q1", "1"): "q1",
        }
        start = "q0"
        accept = {"q0"}
        
        dfa = DFA(states, alphabet, transitions, start, accept)
        
        self.assertTrue(dfa.evaluate("1010"))
        self.assertFalse(dfa.evaluate("101"))
        self.assertTrue(dfa.evaluate("111"))
        self.assertFalse(dfa.evaluate("0"))

    def test_nfa_contains_01(self):
        states = {"q0", "q1", "q2"}
        alphabet = {"0", "1"}
        transitions = {
            ("q0", "0"): {"q0", "q1"},
            ("q0", "1"): {"q0"},
            ("q1", "1"): {"q2"},
        }
        start = "q0"
        accept = {"q2"}
        
        nfa = NFA(states, alphabet, transitions, start, accept)
        
        self.assertTrue(nfa.evaluate("01"))
        self.assertTrue(nfa.evaluate("00101"))
        self.assertFalse(nfa.evaluate("000"))
        self.assertFalse(nfa.evaluate("111"))

if __name__ == "__main__":
    unittest.main()
