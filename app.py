from google import genai
import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()


client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

def generate_content(user_prompt):
    response = client.models.generate_content(
        model = 'gemini-2.5-flash',
        contents = user_prompt
    )
    return response.text



st.title("Smart Assistant")
st.caption("Ask a question and get an answer within seconds. Powerd by Gemini")

user_prompt = st.text_area(
    "Question",
    placeholder = "Enter text here...",
    height=150
)

if st.button("Ask"):
    if user_prompt.strip() == "":
        st.warning("Please enter a question...")
    else:
        with st.spinner("Thinking..."):
            response = generate_content(user_prompt)
        st.success("Done")
        st.write(response)
    