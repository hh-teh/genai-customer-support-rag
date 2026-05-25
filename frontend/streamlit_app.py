# requests : call the FastAPI backend from frontend
# streamlit : UI 
import requests
import streamlit as st

# Backend API endpoint , streamlit --> [user question] --> API URL
API_URL = "http://127.0.0.1:8000/api/chat"

# Confiugre streamlit page title , icon and layout
st.set_page_config(
    page_title="GenAI Customer Support System",
    page_icon="🤖",
    layout="centered"
)

# Page title 
st.title("🤖 GenAI Customer Support System")
st.write("Ask a customer support question and get an AI-generated answer.")

# User Text input box 
user_question = st.text_input(
    "Your question",
    placeholder="Example: How can I cancel my order?"
)

# User clicks button, code runs
if st.button("Ask AI"):

    # Check if input is empty
    if not user_question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):
            # Send POST to FastAPI backend
            response = requests.post(
                API_URL,
                json={"message": user_question}
            )
        # Backend responsd
        if response.status_code == 200:
            data = response.json()
            
            # LLM generated answer
            st.subheader("Answer")
            st.write(data["answer"])

            # retreived sources inside expandable section 
            with st.expander("View retrieved sources"):
                for index, source in enumerate(data["sources"], start=1):
                    st.markdown(f"### Source {index}")

                    st.markdown(f"**Question:** {source['question']}")
                    st.markdown(f"**Intent:** `{source['intent']}`")
                    st.markdown(f"**Category:** `{source['category']}`")

                    st.markdown("**Support Answer:**")
                    st.write(source["answer"])
         
                    
        else:
            st.error("Something went wrong with the backend API.")

            try:
                error_data = response.json()
                st.write(error_data.get("detail", response.text))
            except Exception:
                st.write(response.text)