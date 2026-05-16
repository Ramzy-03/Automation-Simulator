EXAMPLES = {
    "DFA": {
        "Even Number of 0s": {
            "states": "q0,q1",
            "alphabet": "0,1",
            "start": "q0",
            "accept": "q0",
            "transitions": "q0,0 -> q1\nq0,1 -> q0\nq1,0 -> q0\nq1,1 -> q1",
            "input": "1010",
        },
        "Ends with 01": {
            "states": "q0,q1,q2",
            "alphabet": "0,1",
            "start": "q0",
            "accept": "q2",
            "transitions": "q0,0 -> q0\nq0,1 -> q1\nq1,0 -> q2\nq1,1 -> q1\nq2,0 -> q0\nq2,1 -> q1",
            "input": "1101",
        },
    },
    "NFA": {
        "Contains 01": {
            "states": "q0,q1,q2",
            "alphabet": "0,1",
            "start": "q0",
            "accept": "q2",
            "transitions": "q0,0 -> q0,q1\nq0,1 -> q0\nq1,1 -> q2",
            "input": "00101",
        },
        "NFA with Multiple Targets": {
            "states": "q0,q1,q2",
            "alphabet": "0,1",
            "start": "q0",
            "accept": "q2",
            "transitions": "q0,0 -> q0,q1\nq0,1 -> q0\nq1,0 -> q2\nq1,1 -> q2",
            "input": "010",
        },
    },
}
