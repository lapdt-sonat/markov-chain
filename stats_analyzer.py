import numpy as np

def calculate_probability_over_time(P, n_tosses):
    """
    Calculates the probability of reaching the absorbing state(s) over time.
    For single patterns, P is (k+1) x (k+1) and the absorbing state is the last index.
    """
    n_states = P.shape[0]
    # v0 = initial state (1.0 at state 0, 0.0 elsewhere)
    v = np.zeros(n_states)
    v[0] = 1.0

    # Store probability of being in an absorbing state over time
    # Assumes absorbing states are ones where P[i,i] == 1.0
    absorbing_states = np.where(np.diag(P) == 1.0)[0]

    probs_over_time = []

    current_v = v.copy()
    probs_over_time.append(np.sum(current_v[absorbing_states]))

    for _ in range(n_tosses):
        current_v = current_v.dot(P)
        probs_over_time.append(np.sum(current_v[absorbing_states]))

    return probs_over_time

def calculate_expected_time_to_success(P):
    """
    Calculates the Expected Value (Mean Time to Success) using the Fundamental Matrix.
    """
    # Identify transient (non-absorbing) and absorbing states
    absorbing_states = np.where(np.diag(P) == 1.0)[0]
    transient_states = np.where(np.diag(P) != 1.0)[0]

    # If starting state is already absorbing, wait time is 0
    if 0 in absorbing_states:
        return 0.0

    # Extract Q matrix (transitions between transient states)
    Q = P[np.ix_(transient_states, transient_states)]

    # Fundamental Matrix N = (I - Q)^-1
    I = np.eye(Q.shape[0])
    try:
        N = np.linalg.inv(I - Q)
    except np.linalg.LinAlgError:
        return float('inf') # Should not happen for valid patterns

    # Expected number of steps from each transient state is sum of row in N
    # We want the expected steps from the initial state (index 0 of transient states)
    expected_times = np.sum(N, axis=1)

    # The starting state is index 0 in our matrix generation logic
    # In Q, it corresponds to the first row (index 0)
    return expected_times[0]

def analyze_multi_pattern_race(P, absorbing_indices):
    """
    Calculates the probability of each pattern winning the race (absorption probabilities).
    Also returns the expected length of the game.
    """
    absorbing_states = np.array(absorbing_indices)

    # Identify transient states
    n_states = P.shape[0]
    all_states = np.arange(n_states)
    transient_states = np.setdiff1d(all_states, absorbing_states)

    if 0 in absorbing_states:
        return {idx: 1.0 if idx == 0 else 0.0 for idx in absorbing_indices}, 0.0

    # Extract Q (transient to transient) and R (transient to absorbing) matrices
    Q = P[np.ix_(transient_states, transient_states)]
    R = P[np.ix_(transient_states, absorbing_states)]

    # Fundamental Matrix N = (I - Q)^-1
    I = np.eye(Q.shape[0])
    try:
        N = np.linalg.inv(I - Q)
    except np.linalg.LinAlgError:
        # Fallback or error handling
        return {idx: 0.0 for idx in absorbing_indices}, float('inf')

    # Absorption probabilities B = N * R
    B = N.dot(R)

    # Probabilities from starting state (index 0 of transient states)
    win_probs = B[0]

    # Map back to absorbing indices
    results = {absorbing_indices[i]: win_probs[i] for i in range(len(absorbing_indices))}

    # Expected length of game
    expected_length = np.sum(N[0])

    return results, expected_length
