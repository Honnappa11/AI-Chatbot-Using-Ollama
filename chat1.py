# -*- coding: utf-8 -*-
"""
Created on Thu Jun  5 11:32:25 2025

@author: HONNAPPA M S
"""

import streamlit as st
from langchain_ollama import ChatOllama


st.title("Chat Bot With Langchain and Ollama")

with st.form("llm-form"):
    text=st.text_area('Enter your Question or Statement')
    submit=st.form_submit_button('Submit')
    
    
def generate_response(input_text):
    model=ChatOllama(model="llama3.2",base_url="your url")
    
    response=model.invoke(input_text)
    
    return response.content


if "chat_history" not in st.session_state:
    st.session_state['chat_history']=[]
    
    
if submit and text:
    with st.spinner("Generating Response ........"):
        response=generate_response(text)
        st.session_state['chat_history'].append({'user':text,'llama':response})
        st.write(response)
        
        
st.write('##Chat History')
for chat in reversed(st.session_state['chat_history']):
    st.write(f"User :{chat['user']}")
    st.write(f"llama :{chat['llama']}")
    st.write("---------")
        