import logging, opentelemetry.sdk._logs as _l
if not hasattr(_l, 'LoggingHandler'): _l.LoggingHandler = logging.Handler
import os
from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool

@CrewBase
class RealEstateCrew:
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'
    def _llm(self): return LLM(model='gemini/gemini-2.0-flash', api_key=os.getenv('GEMINI_API_KEY'))
    @agent
    def researcher(self) -> Agent: return Agent(config=self.agents_config['researcher'], tools=[SerperDevTool()], llm=self._llm(), verbose=True)
    @agent
    def analyst(self) -> Agent: return Agent(config=self.agents_config['analyst'], llm=self._llm(), verbose=True)
    @agent
    def writer(self) -> Agent: return Agent(config=self.agents_config['writer'], llm=self._llm(), verbose=True)
    @task
    def research_task(self) -> Task: return Task(config=self.tasks_config['research_task'])
    @task
    def analysis_task(self) -> Task: return Task(config=self.tasks_config['analysis_task'])
    @task
    def writing_task(self) -> Task: return Task(config=self.tasks_config['writing_task'])
    @crew
    def crew(self) -> Crew: return Crew(agents=self.agents, tasks=self.tasks, process=Process.sequential, verbose=True)
