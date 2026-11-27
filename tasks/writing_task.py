from crewai import Task


def create_writing_task(agent, topic, analysis_task):
    return Task(
        description=f"""
        Write a professional market research report on {topic}.

        Include:
        1. Executive Summary
        2. Introduction
        3. Market Size and Growth
        4. Major AI Trends
        5. Leading Companies
        6. SWOT Analysis
        7. Opportunities and Challenges
        8. Future Outlook
        9. Recommendations
        10. References

        Requirements:
        - Use concise professional language.
        - Preserve source titles and URLs from research.
        - Label forecasts and estimates clearly.
        - Never invent statistics or references.
        - Use Markdown headings and tables where useful.
        - Target approximately 1,000–1,200 words.
        """,
        expected_output="""
        A concise professional Markdown market research
        report with evidence-based findings and references.
        """,
        agent=agent,
        context=[analysis_task],
        output_file="output/artificial_intelligence_market_report.md"
    )
