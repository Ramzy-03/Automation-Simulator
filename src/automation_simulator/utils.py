import json
import graphviz
from typing import Set, Dict, Tuple, Union, List, Optional
from .models import DFA, NFA

def parse_set(text: str) -> Set[str]:
    """Parses a comma-separated string into a set of strings."""
    return set(x.strip() for x in text.split(",") if x.strip())


def parse_transitions(text: str, is_nfa: bool = False) -> Dict:
    """
    Parses a string of transitions into a dictionary.
    Format: q0,0 -> q1
    For NFA: q0,0 -> q1,q2
    """
    transitions = {}
    lines = text.strip().split("\n")

    for line in lines:
        if "->" not in line:
            continue

        try:
            left, right = line.split("->")
            state, symbol = left.split(",")

            state = state.strip()
            symbol = symbol.strip()

            if is_nfa:
                transitions[(state, symbol)] = set(x.strip() for x in right.split(",") if x.strip())
            else:
                transitions[(state, symbol)] = right.strip()
        except ValueError:
            # Skip malformed lines
            continue

    return transitions


def draw_graph(states: Set[str], transitions: Dict, start: str, accept: Set[str], is_nfa: bool) -> graphviz.Digraph:
    """Generates a Graphviz visualization of the automaton."""
    dot = graphviz.Digraph()
    dot.attr(rankdir='LR')

    for s in states:
        if s in accept:
            dot.node(s, shape="doublecircle")
        else:
            dot.node(s)

    dot.node("start", shape="none", label="")
    dot.edge("start", start)

    for (state, symbol), target in transitions.items():
        if is_nfa:
            for t in target:
                dot.edge(state, t, label=symbol)
        else:
            dot.edge(state, target, label=symbol)

    return dot


def load_json_definition(uploaded_file) -> Optional[tuple]:
    """Loads automaton definition from a JSON file."""
    try:
        data = json.load(uploaded_file)
        return (
            data.get("states", ""),
            data.get("alphabet", ""),
            data.get("start", ""),
            data.get("accept", ""),
            data.get("transitions", ""),
            data.get("input", ""),
        )
    except Exception:
        return None


def evaluate_trace(automaton: Union[DFA, NFA], input_string: str, is_nfa: bool) -> Tuple[bool, List[Tuple[str, List[str]]]]:
    """Evaluates the input string and returns the acceptance result and a trace of states."""
    trace = []

    if is_nfa:
        current_states = {automaton.start}
        trace.append(("start", sorted(list(current_states))))

        for symbol in input_string:
            next_states = set()
            for state in current_states:
                if (state, symbol) in automaton.transitions:
                    next_states.update(automaton.transitions[(state, symbol)])
            current_states = next_states
            trace.append((symbol, sorted(list(current_states))))

        accepted = any(state in automaton.accept for state in current_states)

    else:
        current_state = automaton.start
        trace.append(("start", [current_state]))

        for symbol in input_string:
            if (current_state, symbol) in automaton.transitions:
                current_state = automaton.transitions[(current_state, symbol)]
            else:
                current_state = None
                break
            trace.append((symbol, [current_state] if current_state else []))

        accepted = current_state in automaton.accept if current_state else False

    return accepted, trace
