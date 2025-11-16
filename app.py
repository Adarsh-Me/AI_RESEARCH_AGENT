import streamlit as st
from model.llm import llm
# Import your pipeline from your project folder
from Pipeline.pipeline import pipeline


# -----------------------------
# STREAMLIT UI
# -----------------------------

st.set_page_config(page_title="AI Research Agent", layout="wide")

st.title("🔍 AI Multi-Agent Research Assistant")
st.write("Enter a topic and let the agents search, analyze, cite, and write a full research report.")

query = st.text_input(
    "Enter your research query:",
    placeholder="e.g., Explain the theory of relativity",
)

if st.button("Generate Report"):
    if not query.strip():
        st.warning("Please enter a valid query.")
    else:
        with st.spinner("Running multi-agent pipeline..."):
            try:
                result = pipeline.invoke(query)
                st.write(result)
            except Exception as e:
                st.error(f"Error running pipeline: {e}")
                st.stop()

        st.success("✔ Report generated successfully!")

 
        # Display sections
        if "summary" in result:
            st.subheader("📌 Summary")
            st.write(result["summary"])

        if "citations" in result:
            st.subheader("📚 Citations (APA Format)")
            st.write(result["citations"])

        if "report" in result:
            st.subheader("📝 Final Report")
            st.write(result["report"])
