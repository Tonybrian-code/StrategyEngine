import streamlit as st
import random
import pandas as pd
import numpy as np

# Logic: Monte Carlo Simulation for a Card Game
def run_simulation(target_score, trials=10000):
    wins = 0
    progress_bar = st.progress(0)
    for i in range(trials):
        # Simulate drawing 2 cards (values 1-11)
        hand = random.randint(1, 11) + random.randint(1, 11)
        if hand >= target_score:
            wins += 1
        if i % 1000 == 0:
            progress_bar.progress(i / trials)
    progress_bar.empty()
    return (wins / trials) * 100

st.title("🎯 The Strategic Ace: Pro Simulator")

target = st.number_input("Target Score to Beat (e.g., in Blackjack)", 10, 21, 17)

if st.button("Run 10,000 Simulations"):
    with st.spinner('Calculating odds...'):
        real_prob = run_simulation(target)
        st.metric("Simulated Win Probability", f"{real_prob:.2f}%")
        
        # Displaying the 'Strategic' advice
        if real_prob > 50:
            st.success("Verdict: Mathematically sound to stay aggressive.")
        else:
            st.warning("Verdict: High risk of failure. Consider a tactical fold.")