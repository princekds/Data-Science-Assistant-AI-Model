# ==========================
# Import Required Libraries
# ==========================

import streamlit as st
import pandas as pd

from langchain_ollama import ChatOllama
from langchain_experimental.agents import create_pandas_dataframe_agent


# ==========================
# Streamlit Page Config
# ==========================

st.set_page_config(
    page_title="AI Data Science Assistant",
    page_icon="🤖",
    layout="wide"
)


# ==========================
# Initialize Local Ollama Model
# ==========================

llm = ChatOllama(
    model="llama3.1:8b",
    temperature=0,
    base_url="http://127.0.0.1:11434"
)


# ==========================
# App Title
# ==========================

st.title("🤖 Data Science AI Assistant")

st.write(
    """
Hello! 👋 I am your local AI Data Science Assistant.

I can help you with:

- 📊 Exploratory Data Analysis (EDA)
- 📈 Data statistics
- 🔍 Finding patterns
- 🧹 Data cleaning suggestions
- 🤖 Answering questions about your CSV

Your data stays on your computer.
"""
)


# ==========================
# Sidebar
# ==========================

with st.sidebar:

    st.header("📂 Data Science Assistant")

    st.write(
        """
Upload your CSV file and I will help you explore it.

Features:

✅ Dataset preview  
✅ Data information  
✅ Missing value analysis  
✅ Statistics  
✅ AI-powered data questions
"""
    )

    st.divider()

    st.markdown(
        "<p style='text-align:center;'>Made with ❤️ by Prince Kaushik</p>",
        unsafe_allow_html=True
    )


# ==========================
# Session State
# ==========================

if "started" not in st.session_state:
    st.session_state.started = False


if "agent" not in st.session_state:
    st.session_state.agent = None


if "file_name" not in st.session_state:
    st.session_state.file_name = None



def start_app():

    st.session_state.started = True



# ==========================
# Start Button
# ==========================

st.button(
    "🚀 Let's Get Started!",
    on_click=start_app
)



# ==========================
# Main Application
# ==========================

if st.session_state.started:


    st.header(
        "📊 Exploratory Data Analysis"
    )


    uploaded_file = st.file_uploader(
        "Upload your CSV file",
        type=["csv"]
    )



    if uploaded_file is not None:


        try:


            df = pd.read_csv(
                uploaded_file
            )


            st.success(
                "✅ Dataset uploaded successfully!"
            )


            # --------------------------
            # Preview
            # --------------------------

            st.subheader(
                "👀 Dataset Preview"
            )


            st.dataframe(
                df.head()
            )



            # --------------------------
            # Dataset Information
            # --------------------------

            st.subheader(
                "📌 Dataset Information"
            )


            col1, col2 = st.columns(2)


            with col1:

                st.metric(
                    "Rows",
                    df.shape[0]
                )


            with col2:

                st.metric(
                    "Columns",
                    df.shape[1]
                )



            st.write(
                "Column Names:"
            )

            st.write(
                df.columns.tolist()
            )


            st.write(
                "Data Types:"
            )

            st.write(
                df.dtypes
            )



            # --------------------------
            # Missing Values
            # --------------------------

            st.subheader(
                "🧹 Missing Values"
            )


            missing = df.isnull().sum()


            st.write(
                missing
            )



            # --------------------------
            # Statistics
            # --------------------------

            st.subheader(
                "📈 Basic Statistics"
            )


            st.write(
                df.describe(
                    include="all"
                )
            )



            # ==========================
            # Create AI Agent Once
            # ==========================

            if (
                st.session_state.agent is None
                or st.session_state.file_name != uploaded_file.name
            ):


                with st.spinner(
                    "Creating AI Data Agent..."
                ):


                    st.session_state.agent = create_pandas_dataframe_agent(
                        llm,
                        df,
                        verbose=False,
                        allow_dangerous_code=True
                    )


                    st.session_state.file_name = uploaded_file.name



            # --------------------------
            # AI Data Assistant
            # --------------------------

            st.subheader(
                "🤖 Ask AI About Your Dataset"
            )



            question = st.text_input(
                "Ask something about your dataset:",
                placeholder="Example: Which columns have missing values?"
            )



            if st.button(
                "Generate Answer"
            ):


                if question.strip() == "":


                    st.warning(
                        "Please enter a question."
                    )


                else:


                    try:


                        with st.spinner(
                            "🤖 AI is analyzing your dataset..."
                        ):


                            response = st.session_state.agent.invoke(
                                question
                            )



                        if isinstance(response, dict):

                            st.success(
                                response["output"]
                            )

                        else:

                            st.success(
                                response
                            )



                    except Exception as e:


                        st.error(
                            f"AI Error: {e}"
                        )



        except Exception as e:


            st.error(
                f"File Error: {e}"
            )


