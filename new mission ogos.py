import streamlit as st

# Set page title
st.set_page_config(page_title="Farm Rescue: Digital Gatekeeper (Part 2)", page_icon="🐾")

st.title("🐾 Farm Rescue: Digital Gatekeeper (Part 2)")
st.write("Complete the sentence correctly to unlock the rescue leash!")

# Master List for Part 2 scenarios
missions = {
    "Turtle": {"preposition": "in", "full_answer": "The turtle is in the pool"},
    "Chicken": {"preposition": "in", "full_answer": "The chicken is trapped in the bamboo trees"},
    "Water": {"preposition": "in", "full_answer": "The water is in the well"},
    "Wolf": {"preposition": "on top of", "full_answer": "The wolf is on top of the tower"},
    "Diamond": {"preposition": "inside", "full_answer": "The diamond is inside the chest"},
    "Goat": {"preposition": "under", "full_answer": "The goat is under the sakura tree"}
}

# Student selects which item or animal they found
animal_choice = st.selectbox("Which item/animal are you rescuing?", list(missions.keys()))

# Display the "Fill in the blanks" hint based on Minecraft signs
selected_mission = missions[animal_choice]
st.info(f"**Minecraft Sign says:** {selected_mission['full_answer'].replace(selected_mission['preposition'], '_______')}")

# Input box for the student
student_answer = st.text_input("Type the full correct sentence here:", placeholder="Example: The turtle is in the pool")

# Checking Logic
if st.button("Unlock Rescue"):
    # Strip whitespace and trailing full stops for lenient checking
    cleaned_user_input = student_answer.strip().lower().rstrip(".")
    target_answer = selected_mission['full_answer'].lower().rstrip(".")

    if cleaned_user_input == target_answer:
        st.balloons()
        st.success(f"✅ CORRECT! You have unlocked the rescue for the {animal_choice}!")
        st.markdown("### 🏆 Mission Status: SUCCESS")
        st.write("You may now go back to Minecraft and finish your task.")
    else:
        st.error("❌ INCORRECT! Try again.")
        
        # Check if the preposition itself was typed correctly
        if selected_mission['preposition'] in student_answer.lower():
            st.warning(f"Hint: You got the preposition '{selected_mission['preposition']}' right, but check your spelling or the rest of the sentence!")
        else:
            st.info("Check the sign in Minecraft again. Make sure you are using the correct preposition (IN, ON TOP OF, INSIDE, or UNDER).")

# Sidebar
st.sidebar.markdown("---")
st.sidebar.write("🏫 **Year 4: Module 7 - Helping Out**")
st.sidebar.write("🎯 **Focus:** Prepositions of Place (Part 2)")