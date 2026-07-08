import streamlit as st
from datetime import datetime

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Identity Echo Interface",
    page_icon="🚀",
    layout="centered"
)

# -------------------------------
# Sidebar
# -------------------------------
with st.sidebar:
    st.title("🚀 MirAI Assignment")
    st.write("### Identity Echo Interface")
    st.info(
        """
This application demonstrates:

✅ User Input

✅ Validation

✅ Conditional Statements

✅ Token Estimation

✅ Streamlit UI
"""
    )

# -------------------------------
# Main Title
# -------------------------------
st.title("🚀 The Identity Echo Interface")

st.write(
    "Welcome! Please enter your **Name** and **Message** below and click **Transmit**."
)

st.divider()

# -------------------------------
# Inputs
# -------------------------------
user_name = st.text_input(
    "👤 Enter Your Name",
    placeholder="Example : Sumanth"
)

user_message = st.text_input(
    "💬 Enter Your Message",
    placeholder="Type your message..."
)

st.divider()

# -------------------------------
# Button
# -------------------------------
if st.button("🚀 Transmit", use_container_width=True):

    if user_name.strip() == "":
        st.error("❌ Please provide your name.")

    elif user_message.strip() == "":
        st.warning("⚠ Please type a message to transmit.")

    else:

        st.success("✅ Transmission Successful!")

        st.markdown(f"## 👋 Hello, **{user_name}**")

        st.write("### 📩 Message Received")

        st.info(user_message)

        st.divider()

        # Character Count
        characters = len(user_message)

        # Token Count
        token_count = characters / 4

        # Timestamp
        current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

        st.subheader("📊 System Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Characters", characters)

        with col2:
            st.metric("Estimated Tokens", f"{token_count:.2f}")

        st.info(
            f"🤖 System Check:\n\n"
            f"Your message will consume approximately **{token_count:.2f} tokens**."
        )

        st.divider()

        st.subheader("📋 Transmission Summary")

        st.write(f"**👤 Name :** {user_name}")
        st.write(f"**💬 Message :** {user_message}")
        st.write(f"**📄 Characters :** {characters}")
        st.write(f"**🧠 Estimated Tokens :** {token_count:.2f}")
        st.write(f"**🕒 Submitted At :** {current_time}")

        st.divider()

        # Download Button
        report = f"""
Identity Echo Interface

Name : {user_name}

Message : {user_message}

Characters : {characters}

Estimated Tokens : {token_count:.2f}

Submitted At : {current_time}
"""

        st.download_button(
            label="📥 Download Report",
            data=report,
            file_name="Identity_Echo_Report.txt",
            mime="text/plain"
        )

st.divider()

st.caption("❤️ A Streamlit application developed for MirAI Virtual Summer Internship 2026")