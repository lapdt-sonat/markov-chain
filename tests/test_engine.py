import pytest
import numpy as np
from markov_engine import (
    get_single_pattern_next_state_len,
    generate_single_pattern_matrix,
    get_multi_pattern_next_state,
    generate_multi_pattern_matrix
)
from stats_analyzer import (
    calculate_probability_over_time,
    calculate_expected_time_to_success,
    analyze_multi_pattern_race
)

def test_single_pattern_next_state():
    # Pattern: HTH
    assert get_single_pattern_next_state_len(0, 'H', 'HTH') == 1
    assert get_single_pattern_next_state_len(0, 'T', 'HTH') == 0
    assert get_single_pattern_next_state_len(1, 'H', 'HTH') == 1  # 'HH' -> longest prefix match is 'H' (len 1)
    assert get_single_pattern_next_state_len(1, 'T', 'HTH') == 2  # 'HT' -> len 2
    assert get_single_pattern_next_state_len(2, 'H', 'HTH') == 3  # 'HTH' -> len 3
    assert get_single_pattern_next_state_len(2, 'T', 'HTH') == 0  # 'HTT' -> len 0

def test_generate_single_matrix():
    P = generate_single_pattern_matrix('HH')
    assert P.shape == (3, 3)
    # Row 0: empty -> T (stays empty: 0.5), empty -> H (goes to H: 0.5)
    assert np.allclose(P[0], [0.5, 0.5, 0.0])
    # Row 1: H -> T (goes to empty: 0.5), H -> H (goes to HH: 0.5)
    assert np.allclose(P[1], [0.5, 0.0, 0.5])
    # Row 2: Absorbing
    assert np.allclose(P[2], [0.0, 0.0, 1.0])

def test_expected_time_single():
    # Expected time for HH is 6
    P_HH = generate_single_pattern_matrix('HH')
    assert np.isclose(calculate_expected_time_to_success(P_HH), 6.0)

    # Expected time for HTH is 10
    P_HTH = generate_single_pattern_matrix('HTH')
    assert np.isclose(calculate_expected_time_to_success(P_HTH), 10.0)

    # Expected time for HHH is 14
    P_HHH = generate_single_pattern_matrix('HHH')
    assert np.isclose(calculate_expected_time_to_success(P_HHH), 14.0)

def test_probability_over_time():
    P = generate_single_pattern_matrix('H')
    # For pattern 'H', expected probs:
    # toss 0: 0.0
    # toss 1: 0.5
    # toss 2: 0.75
    probs = calculate_probability_over_time(P, 2)
    assert np.isclose(probs[0], 0.0)
    assert np.isclose(probs[1], 0.5)
    assert np.isclose(probs[2], 0.75)

def test_multi_pattern_next_state():
    patterns = ['HHT', 'THH']
    assert get_multi_pattern_next_state('HH', patterns) == 'HH'
    assert get_multi_pattern_next_state('HHT', patterns) == 'HHT'
    assert get_multi_pattern_next_state('THHH', patterns) == 'THH'
    assert get_multi_pattern_next_state('TTH', patterns) == 'TH'

def test_multi_pattern_matrix_and_analyzer():
    patterns = ['HHT', 'THH']
    P, states, abs_idx = generate_multi_pattern_matrix(patterns)

    results, exp_len = analyze_multi_pattern_race(P, abs_idx)

    # In a fair coin race between HHT and THH, THH wins with probability 3/4
    idx_HHT = abs_idx[0]
    idx_THH = abs_idx[1]

    # States corresponding to the indices
    assert states[idx_HHT] == 'HHT'
    assert states[idx_THH] == 'THH'

    assert np.isclose(results[idx_HHT], 0.25)
    assert np.isclose(results[idx_THH], 0.75)
