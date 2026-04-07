import streamlit as st
from environment import GridEnv
from models import Action

st.set_page_config(layout="centered")
st.title("🎮 Grid Game AI Environment")

if "env" not in st.session_state:
    st.session_state.env = GridEnv()
    st.session_state.state = st.session_state.env.reset()
    st.session_state.done = False

env = st.session_state.env
state = st.session_state.state

# Draw grid
grid_size = state.grid_size

for i in range(grid_size):
    cols = st.columns(grid_size)
    for j in range(grid_size):
        if [i, j] == state.agent_pos:
            cols[j].markdown("🧍")
        elif [i, j] == state.goal_pos:
            cols[j].markdown("🎯")
        else:
            cols[j].markdown("⬜")

st.write(f"Steps: {state.steps}")

# Controls
move = st.selectbox("Move", ["up", "down", "left", "right"])

if st.button("Step"):
    action = Action(move=move)
    new_state, reward, done, _ = env.step(action)

    st.session_state.state = new_state
    st.session_state.done = done

    st.success(f"Reward: {reward}")

if st.button("Reset"):
    st.session_state.env = GridEnv()
    st.session_state.state = st.session_state.env.reset()
    st.session_state.done = False

if st.session_state.done:
    st.success("🎉 Goal Reached!")