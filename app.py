import streamlit as st
import asyncio
from llm import model_output
from tools import cancel_order, send_mail

def main():
    st.set_page_config(page_title="Restaurant Chatbot", page_icon="🍔")
    st.title("🍔 Restaurant Service Chatbot")
    
    st.markdown("""
    Welcome! I can help you cancel your order and send a confirmation email. 
    Just provide your **Order ID** and **Email Address**.
    """)

    # Initialize session state variables
    if "memory" not in st.session_state:
        st.session_state.memory = []

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Accept user input
    if prompt := st.chat_input("E.g., Cancel my order 12345 and email me at test@example.com"):
        
        # Add user message to chat history to render it
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message in chat message container
        with st.chat_message("user"):
            st.markdown(prompt)

        # Process with LLM Backend
        with st.spinner("Processing request..."):
            # Call the local Ollama model securely
            llm_output = model_output(prompt, st.session_state.memory)
            
            # Maintain memory for LLM (following logic inside orchestrator.py)
            st.session_state.memory.append({'role': 'user', 'content': prompt})
            st.session_state.memory.append({'role': 'assistant', 'content': str(llm_output)})
            
            # Build the textual bot response
            response_text = ""
            
            # Step 1: Check Order ID & Execute tool
            if llm_output.order_id is not None:
                cancel_result = asyncio.run(cancel_order(llm_output.order_id))
                if cancel_result['status'] == 'success':
                    response_text += f"✅ **Order:** `{llm_output.order_id}` cancelled successfully.\\n\\n"
                else:
                    response_text += f"❌ **Order:** Failed to cancel order `{llm_output.order_id}` (Reason: {cancel_result['reason']}).\\n\\n"
            else:
                response_text += "❗ Please provide your **Order ID**.\\n\\n"
                
            # Step 2: Check Email & Execute tool
            # (In orchestrator.py, it requires both to finish fully, here we process them together)
            if llm_output.email_id is not None:
                mail_result = asyncio.run(send_mail(llm_output.email_id))
                if mail_result['status'] == 'success':
                     response_text += f"📧 **Email:** Confirmation sent to `{llm_output.email_id}`.\\n\\n"
                else:
                     response_text += f"❌ **Email:** Failed to send mail to `{llm_output.email_id}` (Reason: {mail_result['reason']}).\\n\\n"
            elif llm_output.order_id is not None: 
                # If they gave an order but no email yet
                response_text += "❗ Please provide a valid **Email ID** for confirmation.\\n\\n"

        # Display assistant response in chat message container
        with st.chat_message("assistant"):
            st.markdown(response_text)
            
            # Expandable section for debugging LLM backend JSON parsing
            with st.expander("Show internal LLM Output"):
                st.json(llm_output.model_dump())
            
        # Add assistant textual response to chat history container
        st.session_state.messages.append({"role": "assistant", "content": response_text})

if __name__ == "__main__":
    main()
