import streamlit as st
import requests

BACKEND_URL = st.secrets["be_server_url"]

st.set_page_config(
    page_title="AI Content Generator",
    layout="wide"
)

st.title("🚀 AI Content Generator")

st.write("Generate Blogs, LinkedIn Posts, Captions, Emails and more")

topic = st.text_input("Enter Topic")

technology = st.selectbox(
    "Select Technology",
    [
        "Python",
        "React",
        "MERN",
        "NodeJS",
        "FastAPI",
        "AI",
        "GenAI"
    ]
)

content_type = st.selectbox(
    "Content Type",
    [
        "LinkedIn Post",
        "Blog",
        "Instagram Caption",
        "Twitter Post",
        "Email",
        "YouTube Description"
    ]
)

tone = st.selectbox(
    "Tone",
    [
        "Professional",
        "Technical",
        "Friendly",
        "Casual",
        "Marketing"
    ]
)

if st.button("Generate Content"):

    if not topic:
        st.warning("Please enter a topic")
    else:
        with st.spinner("Generating Content..."):

            try:
                response = requests.post(
                    f"{BACKEND_URL}/generate",
                    params={
                        "topic": topic,
                        "technology": technology,
                        "content_type": content_type,
                        "tone": tone
                    },
                    timeout=60
                )

                if response.status_code == 200:
                    result = response.json()

                    st.success("Content Generated Successfully")

                    st.subheader("Generated Content")

                    st.write(result["content"])

                else:
                    st.error(f"Error: {response.text}")

            except Exception as e:
                st.error(f"Failed to connect: {e}")