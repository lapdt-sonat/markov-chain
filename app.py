import streamlit as st
import markov_engine as me
import stats_analyzer as sa
import visualizer as vz
import re

st.set_page_config(page_title="MarkovChain Coin-Pattern Predictor", layout="wide")

def validate_pattern(pattern):
    pattern = pattern.upper()
    if not re.match(r'^[HT]+$', pattern):
        return False
    if len(pattern) < 2 or len(pattern) > 6:
        return False
    return True

st.title("MarkovChain Coin-Pattern Predictor 🪙")
st.markdown("Simulate and predict the probability of specific sequences (like **HHT**, **TTHH**) appearing in a series of random coin tosses using Absorbing Markov Chains.")

analysis_type = st.sidebar.selectbox("Choose Analysis Type", ["Single Pattern Analysis", "Multi-Pattern Race"])

st.sidebar.markdown("### Coin Parameters")
p_heads = st.sidebar.slider("Probability of Heads P(H)", min_value=0.01, max_value=0.99, value=0.5, step=0.01)

if analysis_type == "Single Pattern Analysis":
    st.header("Single Pattern Analysis")

    col1, col2 = st.columns(2)
    with col1:
        pattern = st.text_input("Enter a pattern (H and T only, length 2-6)", "HHH").upper()
    with col2:
        n_tosses = st.number_input("Number of tosses to simulate", min_value=1, max_value=500, value=20)

    if st.button("Analyze Pattern"):
        if not validate_pattern(pattern):
            st.error("Invalid pattern! Please use only 'H' and 'T', and keep length between 2 and 6.")
        else:
            P = me.generate_single_pattern_matrix(pattern, p_heads=p_heads)
            probs = sa.calculate_probability_over_time(P, n_tosses)
            expected_time = sa.calculate_expected_time_to_success(P)

            final_prob = probs[-1]

            st.markdown(f"### Results for '{pattern}'")
            st.info(f"**Mean Time to Success:** {expected_time:.2f} tosses")
            st.success(f"**Probability of seeing '{pattern}' at least once in {n_tosses} tosses:** {final_prob*100:.2f}%")

            st.markdown("### Convergence Plot")
            fig = vz.plot_probability_curve(probs, pattern)
            st.pyplot(fig)

            with st.expander("Show Transition Matrix"):
                st.dataframe(P)

elif analysis_type == "Multi-Pattern Race":
    st.header("Multi-Pattern Race")
    st.markdown("Predict which of the different patterns will likely appear first.")

    col1, col2 = st.columns(2)
    with col1:
        pattern1 = st.text_input("Pattern 1", "HHT").upper()
    with col2:
        pattern2 = st.text_input("Pattern 2", "THH").upper()

    n_tosses = st.number_input("Number of tosses for convergence plot", min_value=1, max_value=500, value=50)

    if st.button("Run Race Analysis"):
        if not validate_pattern(pattern1) or not validate_pattern(pattern2):
            st.error("Invalid patterns! Please use only 'H' and 'T', and keep lengths between 2 and 6.")
        elif pattern1 == pattern2:
            st.error("Patterns must be different.")
        else:
            patterns = [pattern1, pattern2]
            P, states, abs_idx = me.generate_multi_pattern_matrix(patterns, p_heads=p_heads)

            results, expected_length = sa.analyze_multi_pattern_race(P, abs_idx)

            st.markdown("### Race Results")
            st.info(f"**Expected length of the game:** {expected_length:.2f} tosses")

            col1, col2 = st.columns(2)
            idx1, idx2 = abs_idx[0], abs_idx[1]

            with col1:
                st.metric(f"Probability of '{states[idx1]}' winning", f"{results[idx1]*100:.2f}%")
            with col2:
                st.metric(f"Probability of '{states[idx2]}' winning", f"{results[idx2]*100:.2f}%")

            # Convergence Plot for Multi-Race
            st.markdown("### Convergence Plot")

            import numpy as np

            # To plot convergence, we need to calculate P^n for n tosses
            probs_over_time = {idx: [] for idx in abs_idx}
            v = np.zeros(len(states))
            v[0] = 1.0

            current_v = v.copy()
            for idx in abs_idx:
                probs_over_time[idx].append(current_v[idx])

            for _ in range(n_tosses):
                current_v = current_v.dot(P)
                for idx in abs_idx:
                    probs_over_time[idx].append(current_v[idx])

            fig = vz.plot_multi_race_convergence(probs_over_time, states, abs_idx)
            st.pyplot(fig)

            with st.expander("Show Transition Matrix"):
                st.dataframe(P)
