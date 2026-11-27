from pathlib import Path

from agents.researcher import create_researcher
from agents.analyst import create_analyst
from agents.writer import create_writer

from tasks.research_task import create_research_task
from tasks.analysis_task import create_analysis_task
from tasks.writing_task import create_writing_task


def test_researcher_creation():
    agent = create_researcher()
    assert agent.role == "Senior AI Market Researcher"


def test_analyst_creation():
    agent = create_analyst()
    assert agent is not None


def test_writer_creation():
    agent = create_writer()
    assert agent is not None


def test_search_tool_import():
    from tools.search_tool import collect_search_results
    assert callable(collect_search_results)


def test_report_exists():
    report = Path("output/artificial_intelligence_market_report.md")
    assert report.exists()
    assert report.stat().st_size > 0


def test_report_contains_all_sections():
    report = Path("output/artificial_intelligence_market_report.md")
    content = report.read_text(encoding="utf-8")

    for section in range(1, 11):
        assert f"## {section}." in content


def test_environment_file_is_ignored():
    gitignore = Path(".gitignore").read_text(encoding="utf-8")
    assert ".env" in gitignore