import os
import shutil
import sys
from pathlib import Path

# Add Project 2 directory to sys.path so python can resolve local imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st

from dotenv import load_dotenv

load_dotenv()

from agent import ask_agent

from rag import create_vector_database, UPLOAD_FOLDER


st.set_page_config(

    page_title="AI Research Assistant",

    page_icon="🤖",

    layout="wide"

)


with st.sidebar:

    st.title("🤖 AI Research Assistant")

    st.write("---")

    user_name = st.text_input(

        "Thread ID",

        value="hari"

    )

    uploaded_file = st.file_uploader(

        "Upload PDF",

        type=["pdf"]

    )

    build_button = st.button(

        "Create Knowledge Base"

    )

    st.write("---")

    st.write(

        "Powered by LangChain"

    )


if build_button:

    if uploaded_file is not None:

        os.makedirs(
            UPLOAD_FOLDER,
            exist_ok=True
        )
        file_path = os.path.join(
            UPLOAD_FOLDER,
            uploaded_file.name
        )

        with open(

            file_path,

            "wb"

        ) as f:

            f.write(

                uploaded_file.read()

            )

        create_vector_database(

            file_path

        )

        st.success(

            "Knowledge Base Created"

        )


if "messages" not in st.session_state:

    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(

        message["role"]

    ):

        st.markdown(

            message["content"]

        )


prompt = st.chat_input(

    "Ask Anything..."
)


if prompt:

    st.session_state.messages.append(

        {

            "role":"user",

            "content":prompt

        }

    )

    with st.chat_message("user"):

        st.markdown(prompt)


    with st.chat_message(

        "assistant"

    ):

        with st.spinner(

            "Thinking..."

        ):

            response = ask_agent(

                prompt,

                user_name

            )

            st.markdown(

                response

            )


    st.session_state.messages.append(

        {

            "role":"assistant",

            "content":response

        }

    )