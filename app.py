import streamlit as st
from email_processor import categorize_email, generate_reply

# Page Configuration
st.set_page_config(page_title="AI Email Automator", page_icon="✉️", layout="centered")

st.title("✉️ Smart AI Email Responder")
st.caption("Automate your customer support workflow instantly.")
st.write("---")

# User Input
email_input = st.text_area("Paste Incoming Email Content Here:", height=200, placeholder="Dear Team, I received a broken product...")

if st.button("Process Email & Draft Reply", type="primary"):
    if email_input.strip() == "":
        st.warning("Please enter some text first!")
    else:
        with st.spinner("Analyzing email & drafting response..."):
            try:
                # Step 1: Intent Categorization
                category = categorize_email(email_input)
                
                # Dynamic badge color based on category
                if category == "Complaint":
                    st.error(f"Detected Category: {category}")
                elif category == "Support":
                    st.info(f"Detected Category: {category}")
                else:
                    st.success(f"Detected Category: {category}")
                
                # Step 2: Reply Generation
                ai_reply = generate_reply(email_input, category)
                
                st.write("### 🤖 Suggested AI Draft:")
                st.text_area("You can copy or edit this reply:", value=ai_reply, height=300)
                
            except Exception as e:
                st.error(f"An error occurred: {e}")