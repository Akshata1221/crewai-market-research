
from pathlib import Path
from crewai import Crew, Process

from config.settings import RESEARCH_TOPIC
from tools.search_tool import collect_search_results

from agents.researcher import create_researcher
from agents.analyst import create_analyst
from agents.writer import create_writer

from tasks.research_task import create_research_task
from tasks.analysis_task import create_analysis_task
from tasks.writing_task import create_writing_task


def main():
    print("\n" + "=" * 60)
    print(" AI-POWERED MARKET RESEARCH AUTOMATION")
    print("=" * 60)
    print(f"Research Topic: {RESEARCH_TOPIC}")

    # Step 1: Collect web search results directly in Python
    print("\nCollecting web research...")
    search_context = collect_search_results()

    # Save collected search findings
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    sources_file = output_dir / "research_sources.md"
    sources_file.write_text(
        search_context,
        encoding="utf-8"
    )

    print(f"\nSearch findings saved to: {sources_file}")

    # Step 2: Create agents
    researcher = create_researcher()
    analyst = create_analyst()
    writer = create_writer()

    # Step 3: Create sequential tasks
    research_task = create_research_task(
        researcher,
        RESEARCH_TOPIC,
        search_context
    )

    analysis_task = create_analysis_task(
        analyst,
        RESEARCH_TOPIC,
        research_task
    )

    writing_task = create_writing_task(
        writer,
        RESEARCH_TOPIC,
        analysis_task
    )

    # Step 4: Create Crew
    market_research_crew = Crew(
        agents=[researcher, analyst, writer],
        tasks=[
            research_task,
            analysis_task,
            writing_task
        ],
        process=Process.sequential,
        verbose=True
    )

    # Step 5: Execute workflow
    print("\nStarting market research workflow...\n")
    result = market_research_crew.kickoff()

    print("\n" + "=" * 60)
    print(" MARKET RESEARCH COMPLETED")
    print("=" * 60)
    print(result)

    print("\nGenerated files:")
    print("1. output/research_sources.md")
    print("2. output/artificial_intelligence_market_report.md")


if __name__ == "__main__":
    main()