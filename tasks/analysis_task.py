from crewai import Task


def create_analysis_task(agent, topic, research_task):
    return Task(
        description=f"""
        Analyze the research findings about {topic}.

        Provide:
        1. Brief SWOT analysis.
        2. Major competitors and their strengths.
        3. Three important market opportunities.
        4. Three major risks or challenges.
        5. Short-term market outlook.

        Use only the supplied research.
        Do not invent statistics or unsupported facts.
        Keep the analysis concise and evidence-based.
        """,
        expected_output="""
        Concise strategic analysis with SWOT,
        competitor insights, opportunities,
        risks and market outlook.
        """,
        agent=agent,
        context=[research_task]
    )
