import streamlit as st
import pandas as pd

from analysis import DataAnalyzer
from answer import QuestionAnswer
from visualization import Visualizer
from ai_explainer import AIExplainer

# Page Configuration

st.set_page_config(
    page_title="AI Data Analysis Assistant",
    page_icon="📊",
    layout="wide"
)

# Sidebar
with st.sidebar:
    st.title("⚙ Settings")
    api_key = st.text_input(
        "Groq API Key",
        type="password"
    )
    st.markdown("---")
    uploaded_file = st.file_uploader(
        "Upload CSV Dataset",
        type=["csv"]
    )
    st.markdown("---")
    st.info(
        "Upload any CSV dataset to begin analysis."
    )
# Title
st.title("🤖 AI Data Analysis Assistant")
st.write(
    "Analyze any CSV dataset, ask questions, generate visualizations, and receive AI-powered insights."
)
# Dataset
if uploaded_file is not None:
    analyzer = DataAnalyzer()
    if analyzer.load_dataset(uploaded_file):
        df = analyzer.df
        qa = QuestionAnswer(df)
        visualizer = Visualizer(df)
        info = analyzer.dataset_info()
        # Dashboard Cards
        c1, c2, c3, c4 = st.columns(4)
        c1.metric(
            "Rows",
            info["rows"]
        )
        c2.metric(
            "Columns",
            info["columns"]
        )
        c3.metric(
            "Missing Values",
            sum(info["missing_values"].values())
        )
        c4.metric(
            "Memory (KB)",
            info["memory_usage_kb"]
        )
        # Tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs(
            [
                "📋 Preview",
                "📊 Analysis",
                "❓ Ask AI",
                "📈 Visualization",
                "🤖 Explanation"
            ]
        )
        # Preview
        with tab1:
            st.subheader("Dataset Preview")
            st.dataframe(df)
            st.subheader("Column Types")
            st.json(info["data_types"])

        # Analysis
        with tab2:
            st.subheader("Numeric Summary")
            st.dataframe(
                analyzer.numeric_summary()
            )
            st.subheader("Missing Values")
            st.dataframe(
                analyzer.missing_report()
            )
            st.subheader("Correlation Matrix")
            corr = analyzer.correlation()
            if corr is not None:
                st.dataframe(corr)
            else:
                st.info("No numeric columns available.")

        # Question Answering
        with tab3:
            question = st.text_input(
                "Ask a question about your dataset"
            )
            if st.button(
                "Get Answer"
            ):
                answer = qa.answer_question(question)
                st.success(answer)

        # Visualization
        with tab4:
            if st.button(
                "Generate Visualization"
            ):
                chart_json = visualizer.visualize()
                st.session_state["chart"] = chart_json
                st.image(
                    chart_json["chart_path"]
                )
                st.subheader("Visualization Metadata")
                st.json(chart_json)

        # AI Explanation
        with tab5:
            if st.button(
                "Generate AI Explanation"
            ):
                if api_key == "":
                    st.warning(
                        "Please enter your Groq API key."
                    )
                elif "chart" not in st.session_state:
                    st.warning(
                        "Generate a visualization first."
                    )
                else:
                    explainer = AIExplainer(api_key)
                    with st.spinner(
                        "Analyzing visualization..."
                    ):
                        explanation = explainer.explain(
                            st.session_state["chart"]
                        )
                    st.success(explanation)

    else:
        st.error(
            "Unable to load dataset."
        )
else:
    st.info(
        "Upload a CSV dataset from the sidebar to begin."
    )