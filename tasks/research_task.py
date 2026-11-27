from crewai import Task


def create_research_task(agent, topic, search_context):
    return Task(
        description=f"""
        Research the {topic} using the web search findings below.

        WEB SEARCH FINDINGS:
        {search_context}

        Prepare concise research covering:
        1. Global AI market size and forecasts.
        2. AI industry trends and investment.
        3. Leading AI companies and generative AI adoption.
        4. AI opportunities, risks and regulations.

        Requirements:
        - Use only information supported by the supplied findings.
        - Preserve source titles and URLs.
        - Clearly label estimates and forecasts.
        - Do not invent facts, statistics or references.
        - Mention when the available findings are insufficient.
        """,
        expected_output="""
        Research notes covering market size, trends,
        competitors, adoption, opportunities and risks,
        with source titles and URLs.
        """,
        agent=agent
    )
