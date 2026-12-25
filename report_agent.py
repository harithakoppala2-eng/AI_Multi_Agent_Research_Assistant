import ollama
import json


def report_agent(topic, research_data, analysis, verification):

    print("Report Agent started...")

    if not research_data or not analysis or not verification:
        return "Report skipped: Insufficient research data."

    sources = json.dumps(
        research_data,
        indent=2,
        ensure_ascii=False,
        default=str
    )

    prompt = f"""
You are a professional AI Research Report Agent.

Prepare a structured research report using the
provided research data, analysis and verification.

Research Topic:
{topic}

Research Sources:
{sources}

Research Analysis:
{analysis}

Verification Findings:
{verification}

Generate a professional report with these sections:

1. Research Title
2. Executive Summary
3. Introduction
4. Key Research Findings
5. Applications and Benefits
6. Challenges and Limitations
7. Verification Assessment
8. Future Recommendations
9. Conclusion

Use only the supplied research information.
Include source references where appropriate.
Do not invent facts, statistics or references.
Clearly identify uncertain or unsupported claims.
Use professional Markdown formatting.
"""

    try:

        response = ollama.chat(
            model="llama3.2:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0.2
            }
        )

        report = response["message"]["content"].strip()

        if not report:
            return "Report generation error: Empty response."

        print("Report Agent completed successfully.")

        return report

    except Exception as e:

        return f"Report generation error: {e}"