# This is a Rock Paper Scissors game built with Streamlit.
# It uses st.session_state to maintain the game's state across user interactions.

import streamlit as st
import random

# Initialize session state variables if they don't already exist.
# Session state is crucial in Streamlit to preserve variables between user actions.
if 'player_score' not in st.session_state:
    st.session_state.player_score = 0
if 'computer_score' not in st.session_state:
    st.session_state.computer_score = 0
if 'game_message' not in st.session_state:
    st.session_state.game_message = "Make your move!"

# Function to play a single round of the game.
def play_round(player_choice):
    """
    Determines the winner of a single round and updates the game state.
    """
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)
    
    # Update the game message to show the results of the round.
    st.session_state.game_message = f"You chose: {player_choice}\nComputer chose: {computer_choice}"

    # Determine the winner and update scores.
    if player_choice == computer_choice:
        st.session_state.game_message += "\nIt's a tie!"
    elif (
        (player_choice == "Rock" and computer_choice == "Scissors") or
        (player_choice == "Paper" and computer_choice == "Rock") or
        (player_choice == "Scissors" and computer_choice == "Paper")
    ):
        st.session_state.game_message += "\nYou win!"
        st.session_state.player_score += 1
    else:
        st.session_state.game_message += "\nComputer wins!"
        st.session_state.computer_score += 1

# Set the page title and some introductory text.
st.title("Rock Paper Scissors")
st.write("Welcome to the game! Choose your move below.")

# Display the current scores.
st.markdown(
    f"""
    <div style='text-align: center; padding: 10px; border: 2px solid #333; border-radius: 10px; background-color: #f0f2f6;'>
        <h3>Score</h3>
        <p>Your Score: {st.session_state.player_score} | Computer Score: {st.session_state.computer_score}</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("") # Add a bit of vertical space.

# Create the buttons for the user to make their choice.
col1, col2, col3 = st.columns(3)
with col1:
    st.button("🪨 Rock", on_click=play_round, args=("Rock",))
with col2:
    st.button("📄 Paper", on_click=play_round, args=("Paper",))
with col3:
    st.button("✂️ Scissors", on_click=play_round, args=("Scissors",))

st.write("") # Add a bit of vertical space.

# Display the result of the last round.
st.info(st.session_state.game_message)

# Button to reset the scores.
if st.button("Reset Game", key="reset"):
    st.session_state.player_score = 0
    st.session_state.computer_score = 0
    st.session_state.game_message = "Game has been reset. Make your move!"
    # Rerun the app to show the updated state immediately.
    st.experimental_rerun()
