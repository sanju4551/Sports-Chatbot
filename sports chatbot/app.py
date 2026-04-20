import os
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from groq import Groq

# Configure the Groq API
API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=API_KEY)

# Configure Streamlit page
st.set_page_config(page_title="Sports Helper Chatbot", layout="centered")
st.title("🏟️ Sports Helper Chatbot")
st.subheader("Your AI assistant for sports, players, matches, and fitness tips")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! I'm your sports assistant. Ask me about cricket, football, players, matches, or fitness tips. What would you like to know?"
        }
    ]

def display_messages():
    """Display all messages in the chat history"""
    for msg in st.session_state.messages:
        author = "user" if msg["role"] == "user" else "assistant"
        with st.chat_message(author):
            st.write(msg["content"])

def friendly_wrap(raw_text):
    """Add a sporty and friendly tone"""
    return (
        "Awesome question! 🏅\n\n"
        f"{raw_text.strip()}\n\n"
        "Want more updates on matches, players, or training tips?"
    )

# Display existing messages
display_messages()

# Handle new user input
prompt = st.chat_input("Ask me about cricket, football, players, scores, fitness...")

if prompt:
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Show user message
    with st.chat_message("user"):
        st.write(prompt)

    # Show thinking indicator while processing
    with st.chat_message("assistant"):
        placeholder = st.empty()
        placeholder.write("🤔 Thinking...")

        # Call Groq API
        try:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                max_tokens=1024,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a sports expert assistant. Provide information about sports like cricket, football, basketball, and more. "
                            "Give match insights, player stats, rules, and fitness advice in a fun and easy-to-understand way."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            # Extract response text
            answer = response.choices[0].message.content
            friendly_answer = friendly_wrap(answer)

        except Exception as e:
            friendly_answer = f"I'm sorry, I encountered an error: {e}. Please try again."

        # Replace thinking indicator with actual response
        placeholder.write(friendly_answer)

        # Add assistant response to history
        st.session_state.messages.append({"role": "assistant", "content": friendly_answer})

    # Refresh the page
    st.rerun()