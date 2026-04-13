import numpy as np

def get_single_pattern_next_state_len(current_len, toss, pattern):
    """
    Calculates the next state (length of matched prefix) given the current matched length and a new toss.
    Uses Longest Suffix-Prefix Match logic.
    """
    current_str = pattern[:current_len] + toss
    for i in range(len(current_str), 0, -1):
        if pattern.startswith(current_str[-i:]):
            return i
    return 0

def generate_single_pattern_matrix(pattern, p_heads=0.5):
    """
    Generates the transition matrix for a single target sequence.
    Returns:
        P: numpy array (transition matrix of size (k+1) x (k+1))
    """
    k = len(pattern)
    P = np.zeros((k+1, k+1))

    for i in range(k):
        for toss, prob in [('H', p_heads), ('T', 1 - p_heads)]:
            next_state = get_single_pattern_next_state_len(i, toss, pattern)
            P[i, next_state] += prob

    # Absorbing state: Once you hit the pattern, you stay there
    P[k, k] = 1.0
    return P

def get_multi_pattern_next_state(current_str, patterns):
    """
    Finds the valid next state representation (longest suffix that is a prefix of any pattern).
    If it contains a pattern, it returns that pattern (absorbing).
    """
    # First check if the string contains any of the patterns (absorbing state reached)
    for pattern in patterns:
        if pattern in current_str:
            return pattern

    # Then check for the longest suffix that is a prefix of ANY pattern
    for i in range(len(current_str)):
        suffix = current_str[i:]
        for pattern in patterns:
            if pattern.startswith(suffix):
                return suffix
    return ""

def generate_multi_pattern_matrix(patterns, p_heads=0.5):
    """
    Generates transition matrix for a race between multiple patterns.
    Returns:
        P: numpy array (transition matrix)
        state_list: list of state string names corresponding to matrix indices
        absorbing_indices: list of indices of absorbing states
    """
    state_to_idx = {"": 0}
    state_list = [""]

    queue = [""]
    transitions = {}

    absorbing_states = set(patterns)
    absorbing_indices = []

    while queue:
        current = queue.pop(0)
        current_idx = state_to_idx[current]

        # If it's an absorbing state, it only transitions to itself with probability 1
        if current in absorbing_states:
            transitions[current_idx] = [(current_idx, 1.0)]
            if current_idx not in absorbing_indices:
                absorbing_indices.append(current_idx)
            continue

        transitions[current_idx] = []
        for toss, prob in [('H', p_heads), ('T', 1 - p_heads)]:
            next_str = current + toss
            next_state = get_multi_pattern_next_state(next_str, patterns)

            if next_state not in state_to_idx:
                state_to_idx[next_state] = len(state_list)
                state_list.append(next_state)
                queue.append(next_state)

            transitions[current_idx].append((state_to_idx[next_state], prob))

    n_states = len(state_list)
    P = np.zeros((n_states, n_states))
    for src, dests in transitions.items():
        for dest, prob in dests:
            P[src, dest] += prob

    # Ensure absorbing indices are correctly identified and sorted
    absorbing_indices = [state_to_idx[p] for p in patterns if p in state_to_idx]

    return P, state_list, absorbing_indices
