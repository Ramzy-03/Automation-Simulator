# 🤖 Automation Simulator

## About
A professional, interactive web application for simulating and visualizing Deterministic Finite Automata (DFA) and Non-deterministic Finite Automata (NFA). Built with Python, Streamlit, and Graphviz.

---

## ✨ Features

- **DFA & NFA Support**: Full support for both deterministic and non-deterministic finite automata.
- **Interactive UI**: Easy-to-use interface for defining states, alphabet, transitions, and start/accept states.
- **Real-time Visualization**: Dynamic graph generation using Graphviz to visualize the automaton's structure.
- **Step-by-Step Trace**: Detailed evaluation trace showing state transitions for each input symbol.
- **JSON Import/Export**: Load automaton definitions from JSON files for quick testing and sharing.
- **Example Library**: Built-in examples to help users understand common automata patterns.

---

## 🛠️ Tech Stack

- **Frontend**: [Streamlit](https://streamlit.io/)
- **Backend**: Python 3.x
- **Visualization**: [Graphviz](https://graphviz.org/)
- **Styling**: Custom CSS for a modern look and feel.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher.
- **Graphviz**: The application uses Graphviz for visualization.
  - **Windows**:
    1. Download the installer from [Graphviz Download Page](https://graphviz.org/download/#windows).
    2. During installation, make sure to select the option to **"Add Graphviz to the system PATH for all users"** or **"Add Graphviz to the system PATH for current user"**.
    3. Restart your terminal or computer after installation.

### Installation & Running (Windows)

The easiest way to get started on Windows is to use the provided launchers. They will automatically create a virtual environment, install dependencies, and start the app.

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/automation-simulator.git
   cd automation-simulator
   ```

2. **Run the application**:
   - Double-click `Run.bat` (Command Prompt)
   - OR run `.\Run.ps1` in PowerShell.

### Manual Installation (All Platforms)

1. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install the package**:
   ```bash
   pip install .
   ```

3. **Run the application**:
   ```bash
   streamlit run main.py
   ```

---

## 🛠️ Troubleshooting (Windows)

- **'dot' is not recognized**: This means Graphviz is not in your PATH. Ensure you followed the Graphviz installation steps above and restarted your terminal.
- **Execution Policy Error (PowerShell)**: If you cannot run `Run.ps1`, you may need to set the execution policy:
  ```powershell
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  ```

---

## 📂 Project Structure

```text
automation-simulator/
├── src/
│   └── automation_simulator/
│       ├── __init__.py
│       ├── app.py           # Streamlit UI and main logic
│       ├── models.py        # DFA and NFA class definitions
│       ├── utils.py         # Parsing, visualization, and helper functions
│       └── examples.py      # Predefined example automata
├── docs/                    # Documentation files
├── tests/                   # Unit tests
├── main.py                  # Entry point for Streamlit
├── requirements.txt         # Project dependencies
├── .gitignore               # Git ignore rules
└── README.md                # Project documentation
```

---

## 📝 Usage Guide

1. **Choose Automaton Type**: Select between DFA and NFA in the sidebar.
2. **Define Automaton**:
   - **States**: Comma-separated list (e.g., `q0, q1, q2`).
   - **Alphabet**: Comma-separated list (e.g., `0, 1`).
   - **Start State**: The initial state (e.g., `q0`).
   - **Accept States**: Comma-separated list of final states (e.g., `q2`).
3. **Set Transitions**:
   - Format: `current_state, symbol -> next_state`
   - Example (DFA): `q0, 0 -> q1`
   - Example (NFA): `q0, 0 -> q1, q2`
4. **Test String**: Enter a string to evaluate and click **Evaluate**.
5. **Visualize**: View the generated graph at the bottom of the page.

---

## 📜 License

This project is for educational purposes.
"# Automation-Simulator" 
