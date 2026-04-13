# MarkovChain Coin-Pattern Predictor 🪙

A mathematical tool and interactive web application designed to simulate and predict the probability of specific sequences (e.g., HHT, TTHH, HTHTHT) appearing in a series of random coin tosses.

By leveraging **Absorbing Markov Chains**, this project transforms a simple game of chance into a structured state-transition model, allowing for precise expected value calculations and probability forecasting without brute-force simulation.

## Features

- **Single Pattern Analysis:** Automatically generates transition matrices for any user-defined sequence of 'H' (Heads) and 'T' (Tails). Calculates the exact expected number of tosses (Mean Time to Success) required to see the pattern, and plots the cumulative probability of success over a given number of tosses.
- **Multi-Pattern Race:** Pits two different patterns against each other (e.g., HHT vs THH) to calculate the exact mathematical probability of which pattern will appear first.
- **Non-Fair Coins:** Adjust the probability of Heads (e.g., `P(H) = 0.6`) and see how it dynamically affects the transition matrix and wait times.
- **Interactive Visualizations:** Built-in matplotlib convergence plotting highlights key milestones like the 50% probability threshold.

## Project Structure

- `app.py`: The Streamlit web interface for interacting with the predictor.
- `markov_engine.py`: The logic engine responsible for state transitions, longest suffix-prefix matching, and transition matrix generation.
- `stats_analyzer.py`: The analytics module that uses numpy to perform matrix exponentiation and Fundamental Matrix calculations.
- `visualizer.py`: Matplotlib plotting tools for generating convergence curves.
- `tests/`: A pytest suite ensuring the mathematical models and logic engines are completely accurate.

## Setup & Installation

**Prerequisites:**
- Python 3.8 or higher.

**1. Clone the repository** (if applicable) and navigate to the project directory:
```bash
cd markov-predictor
```

**2. Install Dependencies**
It is recommended to use a virtual environment. Install the required packages via pip:
```bash
pip install -r requirements.txt
```

**3. Run the Application**
Launch the Streamlit web server:
```bash
streamlit run app.py
```
This will automatically open the interactive web application in your default browser at `http://localhost:8501`.

## Running the Tests

To verify the mathematical accuracy and logic of the engine, you can run the provided test suite. Ensure you set the `PYTHONPATH` correctly so the test files can import the modules:

```bash
PYTHONPATH=. pytest tests/test_engine.py
```
