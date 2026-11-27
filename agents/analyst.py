from crewai import Agent
from config.settings import llm


def create_analyst():
    return Agent(
        role="Strategic AI Market Analyst",
        goal=(
            "Analyze Artificial Intelligence market research "
            "and identify industry trends, market opportunities, "
            "competitive strategies, challenges and risks."
        ),
        backstory=(
            "You are a senior business strategist specializing "
            "in artificial intelligence and technology markets. "
            "You transform research findings into actionable "
            "business insights using SWOT analysis, competitor "
            "analysis and market trend evaluation."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False
    )