from typing import Set, Dict, Tuple, Union, List, Optional

class DFA:
    """
    Deterministic Finite Automaton (DFA) representation.
    """
    def __init__(
        self, 
        states: Set[str], 
        alphabet: Set[str], 
        transitions: Dict[Tuple[str, str], str], 
        start: str, 
        accept: Set[str]
    ):
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.start = start
        self.accept = accept

    def evaluate(self, string: str) -> bool:
        """Evaluates if the given string is accepted by the DFA."""
        current_state = self.start

        for symbol in string:
            if (current_state, symbol) not in self.transitions:
                return False
            current_state = self.transitions[(current_state, symbol)]

        return current_state in self.accept


class NFA:
    """
    Non-deterministic Finite Automaton (NFA) representation.
    """
    def __init__(
        self, 
        states: Set[str], 
        alphabet: Set[str], 
        transitions: Dict[Tuple[str, str], Set[str]], 
        start: str, 
        accept: Set[str]
    ):
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.start = start
        self.accept = accept

    def evaluate(self, string: str) -> bool:
        """Evaluates if the given string is accepted by the NFA."""
        current_states = {self.start}

        for symbol in string:
            next_states = set()

            for state in current_states:
                if (state, symbol) in self.transitions:
                    next_states.update(self.transitions[(state, symbol)])

            if not next_states:
                return False

            current_states = next_states

        return any(state in self.accept for state in current_states)
