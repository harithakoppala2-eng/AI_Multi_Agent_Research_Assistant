from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from research_agent import research_agent
from analysis_agent import analysis_agent
from verification_agent import verification_agent
from report_agent import report_agent


class ResearchState(TypedDict, total=False):
    topic: str
    research_data: list
    analysis: str
    verification: str
    report: str
    error: str


def research_node(state: ResearchState):

    results = research_agent(state["topic"])

    if not results:
        return {
            "research_data": [],
            "error": "No valid research sources found."
        }

    return {"research_data": results}


def analysis_node(state: ResearchState):

    result = analysis_agent(
        state["topic"],
        state["research_data"]
    )

    if not result or result.startswith(
        ("Analysis error:", "No research data")
    ):
        return {"error": result or "Empty analysis."}

    return {"analysis": result}


def verification_node(state: ResearchState):

    result = verification_agent(
        state["topic"],
        state["research_data"],
        state["analysis"]
    )

    if not result or result.startswith(
        ("Verification error:", "Verification skipped",
         "Insufficient")
    ):
        return {"error": result or "Empty verification."}

    return {"verification": result}


def report_node(state: ResearchState):

    result = report_agent(
        state["topic"],
        state["research_data"],
        state["analysis"],
        state["verification"]
    )

    if not result or result.startswith(
        ("Report generation error:", "Report skipped",
         "Insufficient")
    ):
        return {"error": result or "Empty report."}

    return {"report": result}


def check_status(state: ResearchState):

    if state.get("error"):
        return "stop"

    return "continue"


builder = StateGraph(ResearchState)

builder.add_node("research", research_node)
builder.add_node("analysis", analysis_node)
builder.add_node("verification", verification_node)
builder.add_node("report", report_node)

builder.add_edge(START, "research")

builder.add_conditional_edges(
    "research",
    check_status,
    {"continue": "analysis", "stop": END}
)

builder.add_conditional_edges(
    "analysis",
    check_status,
    {"continue": "verification", "stop": END}
)

builder.add_conditional_edges(
    "verification",
    check_status,
    {"continue": "report", "stop": END}
)

builder.add_edge("report", END)

workflow = builder.compile()


if __name__ == "__main__":

    topic = input("Enter research topic: ").strip()

    if not topic:
        print("Please enter a valid research topic.")

    else:
        result = workflow.invoke({
            "topic": topic,
            "error": ""
        })

        if result.get("error"):
            print("\nWorkflow failed:")
            print(result["error"])

        else:
            print("\n" + "=" * 50)
            print("FINAL RESEARCH REPORT")
            print("=" * 50)
            print(result["report"])