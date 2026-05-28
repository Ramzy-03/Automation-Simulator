import streamlit as st
import logging
from .models import DFA, NFA
from .utils import parse_set, parse_transitions, draw_graph, load_json_definition, evaluate_trace
from .examples import EXAMPLES

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def main():
    st.set_page_config(page_title="Automation Simulator", layout="wide", page_icon="🤖")

    st.markdown("""
    <style>
    .title {
        font-size: 36px;
        font-weight: bold;
        text-align: center;
        animation: fadeIn 1.5s ease-in;
    }

    .Byline {
        font-size: 24px;
        text-align: center;
        margin: 10px 0;
    }

    .ID {
        font-size: 18px;
        text-align: center;
        margin: 10px 0;
    }

    .card {
        padding: 20px;
        border-radius: 12px;
        background: #111;
        color: white;
        box-shadow: 0px 0px 20px rgba(0,0,0,0.5);
    }

    @keyframes fadeIn {
        from {opacity: 0; transform: translateY(-20px);}
        to {opacity: 1; transform: translateY(0);}
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="title">🤖 Automation Simulator</div>', unsafe_allow_html=True)
    logger.info("Application started")

    st.sidebar.title("⚙️ Settings")

    automaton_type = st.sidebar.radio("Choose Automaton", ["DFA", "NFA"])
    is_nfa = automaton_type == "NFA"

    selected_example = st.sidebar.selectbox(
        "Load example definition",
        ["Custom"] + list(EXAMPLES[automaton_type].keys()),
    )

    uploaded_file = st.sidebar.file_uploader("Upload automaton JSON", type=["json"])

    if uploaded_file is not None:
        loaded = load_json_definition(uploaded_file)
        if loaded is None:
            st.sidebar.error("Invalid JSON file.")
            states_default = "q0,q1,q2"
            alphabet_default = "0,1"
            start_default = "q0"
            accept_default = "q2"
            transitions_default = "q0,0 -> q0\nq0,1 -> q1\nq1,1 -> q2"
            input_default = "101"
        else:
            states_default, alphabet_default, start_default, accept_default, transitions_default, input_default = loaded
    else:
        example_data = EXAMPLES[automaton_type].get(selected_example)
        if example_data:
            states_default = example_data["states"]
            alphabet_default = example_data["alphabet"]
            start_default = example_data["start"]
            accept_default = example_data["accept"]
            transitions_default = example_data["transitions"]
            input_default = example_data["input"]
        else:
            states_default = "q0,q1,q2"
            alphabet_default = "0,1"
            start_default = "q0"
            accept_default = "q2"
            transitions_default = "q0,0 -> q0\nq0,1 -> q1\nq1,1 -> q2"
            input_default = "101"

    col1, col2 = st.columns(2)

    with col1:
        states_input = st.text_input("States (comma separated)", states_default)
        alphabet_input = st.text_input("Alphabet (comma separated)", alphabet_default)
        start_state = st.text_input("Start State", start_default)
        accept_states = st.text_input("Accept States (comma separated)", accept_default)

    with col2:
        st.markdown("### Transitions")
        st.info("Format: `state,symbol -> next_state`. For NFA multiple targets: `q0,0 -> q1,q2`")
        transitions_text = st.text_area("Transition Function", transitions_default, height=180)

    states_set = parse_set(states_input)
    alphabet_set = parse_set(alphabet_input)
    accept_set = parse_set(accept_states)
    transitions_dict = parse_transitions(transitions_text, is_nfa)

    if is_nfa:
        automaton = NFA(states_set, alphabet_set, transitions_dict, start_state, accept_set)
    else:
        automaton = DFA(states_set, alphabet_set, transitions_dict, start_state, accept_set)

    st.markdown("---")
    st.markdown("### 🔤 Test String")
    input_string = st.text_input("Enter String to Evaluate", input_default)

    if st.button("🚀 Evaluate", use_container_width=True):
        logger.info(f"Evaluating {automaton_type} with input: '{input_string}'")
        accepted, trace = evaluate_trace(automaton, input_string, is_nfa)

        if accepted:
            st.success("✅ **Accepted!** The string belongs to the language.")
            logger.info("Result: Accepted")
        else:
            st.error("❌ **Rejected.** The string does not belong to the language.")
            logger.info("Result: Rejected")

        with st.expander("🔍 Show evaluation trace", expanded=True):
            for step, states_out in trace:
                st.write(f"Input: `{step}` → Current States: `{states_out}`")

    st.markdown("---")
    st.markdown("### 📊 Automaton Visualization")

    try:
        graph = draw_graph(states_set, transitions_dict, start_state, accept_set, is_nfa)
        st.graphviz_chart(graph)
    except Exception as e:
        st.warning(f"Could not render graph: {e}")

if __name__ == "__main__":
    main()
