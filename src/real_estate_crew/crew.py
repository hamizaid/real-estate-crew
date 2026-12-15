import logging, opentelemetry.sdk._logs as _otel_logs
if not hasattr(_otel_logs, 'LoggingHandler'):
    _otel_logs.LoggingHandler = logging.Handler

import os
from crewai import Agent, Crew, Process, Task, LLM
from crewai_tools import SerperDevTool

def build_crew():
    llm = LLM(model="gemini/gemini-2.0-flash", api_key=os.getenv("GEMINI_API_KEY"))
    search_tool = SerperDevTool()
    researcher = Agent(
        role="Real Estate Market Researcher",
        goal="Research accurate, up-to-date real estate market trends, data, and insights on {topic}",
        backstory="Expert real estate analyst skilled at finding verified market data and trends.",
        tools=[search_tool],
        llm=llm,
        verbose=True
    )
    analyst = Agent(
        role="Real Estate Investment Analyst",
        goal="Analyze market research on {topic} to extract actionable investment insights and ROI opportunities",
        backstory="Senior property investment strategist specializing in risk-adjusted returns and market timing.",
        llm=llm,
        verbose=True
    )
    writer = Agent(
        role="Real Estate LinkedIn Content Strategist",
        goal="Write an engaging, high-converting LinkedIn post based on the investment analysis of {topic}",
        backstory="Top real estate thought-leadership copywriter known for crisp, high-engagement LinkedIn posts.",
        llm=llm,
        verbose=True
    )
    t1 = Task(description="Research key facts, numbers, and recent trends about {topic}.", expected_output="Detailed bulleted market research report with data points.", agent=researcher)
    t2 = Task(description="Analyze the research findings on {topic} and identify key investment takeaways, opportunities, and risks.", expected_output="Structured investment analysis summary.", agent=analyst)
    t3 = Task(description="Create a polished, engaging LinkedIn post summarizing the investment insights on {topic} with a strong hook and call to action.", expected_output="Ready-to-publish LinkedIn post.", agent=writer)
    return Crew(agents=[researcher, analyst, writer], tasks=[t1, t2, t3], process=Process.sequential, verbose=True)
