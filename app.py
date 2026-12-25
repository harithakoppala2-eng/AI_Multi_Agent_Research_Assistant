import streamlit as st
from workflow import workflow
from datetime import datetime
from urllib.parse import urlparse


st.set_page_config(
    page_title="AI Multi-Agent Research Assistant",
    page_icon="🤖",
    layout="wide"
)


st.title("🤖 AI Multi-Agent Research Assistant")

st.subheader(
    "Intelligent Research, Analysis and Report Generation"
)

st.caption(
    "Powered by LangGraph, Ollama, Llama 3.2 and Web Search"
)

st.divider()


# Sidebar

with st.sidebar:

    st.header("⚙️ System Information")

    st.success("Local AI Model: Llama 3.2")

    st.info("Orchestration: LangGraph")

    st.write("### AI Agents")

    st.write("🔍 Research Agent")
    st.write("📊 Analysis Agent")
    st.write("🛡️ Verification Agent")
    st.write("📝 Report Agent")

    st.divider()

    st.write("### Project Features")

    st.write("• Multi-Agent Architecture")
    st.write("• Automated Web Research")
    st.write("• AI-Powered Analysis")
    st.write("• Evidence Assessment")
    st.write("• Report Generation")
    st.write("• Downloadable Reports")

    st.divider()

    st.caption("No paid LLM API required")


# Dashboard metrics

col1, col2, col3, col4 = st.columns(4)

col1.metric("AI Agents", "4")
col2.metric("LLM Model", "Llama 3.2")
col3.metric("LLM API Cost", "$0")
col4.metric("AI Inference", "Local")

st.divider()


# Research input

st.header("🔎 Start Your Research")

topic = st.text_area(
    "Enter your research topic",
    placeholder="Example: Applications of AI in Healthcare",
    height=100
)

start_button = st.button(
    "🚀 Start Research",
    type="primary",
    use_container_width=True
)


# Session state

if "research_result" not in st.session_state:
    st.session_state.research_result = None

if "research_topic" not in st.session_state:
    st.session_state.research_topic = ""


# Agent workflow

if start_button:

    st.session_state.research_result = None

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        progress = st.progress(0)

        status = st.empty()

        agent_names = {
            "research": "Research Agent",
            "analysis": "Analysis Agent",
            "verification": "Verification Agent",
            "report": "Report Agent"
        }

        result = {
            "topic": topic.strip(),
            "error": ""
        }

        completed = 0

        try:

            status.info("🔍 Starting Research Agent...")

            for update in workflow.stream(
                result.copy(),
                stream_mode="updates"
            ):

                for node, output in update.items():

                    if not isinstance(output, dict):
                        continue

                    result.update(output)

                    if result.get("error"):
                        break

                    if node in agent_names:

                        completed += 1

                        progress.progress(
                            min(completed / 4, 1.0)
                        )

                        status.success(
                            f"✅ {agent_names[node]} completed."
                        )

                if result.get("error"):
                    break

            if result.get("error"):

                status.error(result["error"])

            elif not result.get("report"):

                status.error("No report was generated.")

            else:

                progress.progress(100)

                status.success(
                    "All four AI agents completed successfully!"
                )

                st.session_state.research_result = result

                st.session_state.research_topic = topic.strip()

        except Exception as e:

            status.error(f"Workflow error: {e}")


# Display results

result = st.session_state.research_result

if result:

    st.divider()

    st.header("📚 Research Results")

    st.write(
        f"**Research Topic:** "
        f"{st.session_state.research_topic}"
    )

    research_data = result.get("research_data", [])

    tab1, tab2, tab3, tab4 = st.tabs([
        "🔍 Research Sources",
        "📊 Analysis",
        "🛡️ Verification",
        "📝 Final Report"
    ])


    # Research sources

    with tab1:

        st.subheader("Collected Research Sources")

        if isinstance(research_data, list):

            for index, source in enumerate(
                research_data, start=1
            ):

                if isinstance(source, dict):

                    title = source.get(
                        "title",
                        f"Source {index}"
                    )

                    url = source.get(
                        "url",
                        source.get("href", "")
                    )

                    content = source.get(
                        "content",
                        source.get("body", "")
                    )

                    with st.expander(
                        f"{index}. {title}"
                    ):

                        if url:

                            parsed = urlparse(url)

                            if (
                                parsed.scheme in ("http", "https")
                                and parsed.hostname
                            ):

                                st.link_button(
                                    "Open Research Source",
                                    url
                                )

                        st.write(content)

                else:

                    st.write(source)

        else:

            st.write(research_data)


    # Analysis results

    with tab2:

        st.subheader("Research Analysis")

        st.markdown(
            result.get("analysis", "No analysis available.")
        )


    # Verification results

    with tab3:

        st.subheader("Verification Assessment")

        st.markdown(
            result.get(
                "verification",
                "No verification available."
            )
        )

        st.info(
            "AI verification is based on retrieved sources "
            "and does not guarantee factual accuracy."
        )


    # Final report

    with tab4:

        st.subheader("Generated Research Report")

        report = result.get("report", "")

        st.markdown(report)

        st.divider()

        filename = (
            "research_report_"
            + datetime.now().strftime("%Y%m%d_%H%M%S")
            + ".md"
        )

        st.download_button(
            label="📥 Download Research Report",
            data=report,
            file_name=filename,
            mime="text/markdown",
            use_container_width=True
        )


# Footer

st.divider()

st.caption(
    "AI Multi-Agent Research Assistant | "
    "Python • Streamlit • LangGraph • Ollama"
)