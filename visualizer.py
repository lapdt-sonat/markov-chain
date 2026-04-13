import matplotlib.pyplot as plt
import numpy as np

def plot_probability_curve(probs_over_time, pattern_name):
    """
    Plots the probability of seeing the pattern over time.
    Highlights the 50% threshold.
    """
    fig, ax = plt.subplots(figsize=(10, 6))

    tosses = np.arange(len(probs_over_time))

    # Plot the curve
    ax.plot(tosses, probs_over_time, label=f"Probability of {pattern_name}", color='#1f77b4', linewidth=2)

    # Highlight 50% threshold
    ax.axhline(y=0.5, color='r', linestyle='--', alpha=0.5, label="50% Threshold")

    # Find where it crosses 50%
    threshold_idx = next((i for i, p in enumerate(probs_over_time) if p >= 0.5), None)
    if threshold_idx is not None:
        ax.plot(threshold_idx, probs_over_time[threshold_idx], 'ro')
        ax.annotate(f"{threshold_idx} tosses\n({probs_over_time[threshold_idx]*100:.1f}%)",
                    xy=(threshold_idx, probs_over_time[threshold_idx]),
                    xytext=(threshold_idx + 2, 0.4),
                    arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=5))

    ax.set_xlabel("Number of Tosses")
    ax.set_ylabel("Cumulative Probability")
    ax.set_title(f"Convergence Plot: Probability of Observing '{pattern_name}'")
    ax.set_ylim(-0.05, 1.05)
    ax.set_xlim(0, len(probs_over_time) - 1)
    ax.grid(True, alpha=0.3)
    ax.legend()

    return fig

def plot_multi_race_convergence(probs_dict_over_time, state_names, abs_indices):
    """
    Plots the probability curves for multiple patterns competing in a race.
    probs_dict_over_time is expected to be a dict mapping absorbing index to a list of probabilities over time.
    """
    fig, ax = plt.subplots(figsize=(10, 6))

    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']

    toss_count = 0
    for i, idx in enumerate(abs_indices):
        pattern_name = state_names[idx]
        probs = probs_dict_over_time[idx]
        toss_count = len(probs)
        tosses = np.arange(toss_count)

        ax.plot(tosses, probs, label=f"Probability of {pattern_name} winning", color=colors[i % len(colors)], linewidth=2)

    ax.set_xlabel("Number of Tosses")
    ax.set_ylabel("Cumulative Probability")
    ax.set_title("Multi-Pattern Race Convergence")
    ax.set_ylim(-0.05, 1.05)
    ax.set_xlim(0, toss_count - 1)
    ax.grid(True, alpha=0.3)
    ax.legend()

    return fig
