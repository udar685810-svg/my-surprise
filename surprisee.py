import streamlit as st

# Set page title and icon
st.set_page_config(page_title="A Surprise for You!", page_icon="❤️")

# Initialize the "state" so the app remembers what was clicked
if 'choice' not in st.session_state:
    st.session_state.choice = None

st.title("Say 'I LOVE YOU'!")

# --- SCENARIO 1: SHE CLICKED 'NO' ---
if st.session_state.choice == "no":
    # Link to a GIF of Dudu with a gun/angry
    st.image(
        "https://media.tenor.com/zWTsSqX7EHYAAAAm/dudu-pew-dudu-gun.webp",
        caption="WRONG ANSWER! 🔫")
    st.warning("Dudu is firing! Quick, change your mind!")
    if st.button("Okay, okay! Let's say it!"):
        st.session_state.choice = "yes"
        st.rerun()

# --- SCENARIO 2: SHE CLICKED 'LET'S SAY' ---
elif st.session_state.choice == "yes":
    # Link to a GIF of Bubu and Dudu hugging
    st.image(
        "https://media.tenor.com/r0VCmLiA3mEAAAAm/sseeyall-bubu-dudu.webp")
    st.balloons()  # This adds a celebration effect!
    st.success("YAAAAAY! Bubu and Dudu are happy! ❤️")

# --- INITIAL STATE: THE QUESTION ---
else:
    # Link to a GIF of Dudu targeting/waiting
    st.image(
        "https://media.tenor.com/mX64AbW856EAAAAm/dudu-dudu-angry.webp")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Let's say"):
            st.session_state.choice = "yes"
            st.rerun()
    with col2:
        if st.button("No"):
            st.session_state.choice = "no"
            st.rerun()