import os
import streamlit as st


st.title("Chatbot using Langchain and Streamlit")
st.write("This is a simple chatbot application using Langchain and Streamlit.")

st.sidebar.header("API Configuration")
api = st.sidebar.text_input("OpenAI API Key", type="password")
model = st.sidebar.selectbox("Model", ["gpt-3.5-turbo", "gpt-4"], index=0)

if api:
    try:
        os.environ["OPENAI_API_KEY"] = api

        from langchain_openai import ChatOpenAI
        from langchain.chains import ConversationChain
        from langchain.memory import ConversationBufferMemory
        from langchain.prompts import PromptTemplate

        template = """You are a helpful AI assistant. 
            Always provide clear, detailed, and well-structured answers. 
            Explain step by step when necessary. 
            Elaborate instead of giving short answers.

            Current conversation:
            {history}
            Human: {input}
            AI:"""

        prompt = PromptTemplate(input_variables=["history", "input"], template=template)

        if "conversation" not in st.session_state:
            llm = ChatOpenAI(model=model)
            memory = ConversationBufferMemory(return_messages=True)
            st.session_state.conversation = ConversationChain(llm=llm, memory=memory, prompt=prompt, verbose=True)

        conversation = st.session_state.conversation

        if "messages" not in st.session_state:
            
            st.session_state.messages = []

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.write(message["content"])

        # Chat input
        if prompt := st.chat_input("Type your message..."):
            # Save user message
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.write(prompt)

            with st.spinner("Assistant is typing..."):
                reply = conversation.invoke({"input": prompt})
            response = f"Echo: {reply['response']}"  # Replace with LLM call
            st.session_state.messages.append({"role": "assistant", "content": response})
            with st.chat_message("assistant"):
                st.write(response)
    except Exception as e:
        st.error(f"Error: {e}")

st.sidebar.button("Clear Chat", on_click=lambda: st.session_state.clear())



