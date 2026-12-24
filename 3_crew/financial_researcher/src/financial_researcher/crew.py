# src/financial_researcher/crew.py
from crewai import LLM, Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool

def gpt(agent_config):
    """CrewAI envía `stop`, que GPT-6 solo admite sin razonamiento."""
    return LLM(model=agent_config["llm"], reasoning_effort="none", allowed_openai_params=["reasoning_effort"])


@CrewBase
class ResearchCrew():
    """Crew para investigación financiera y creación de informes"""

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'], llm=gpt(self.agents_config['researcher']),
            verbose=True,
            tools=[SerperDevTool()]
        )

    @agent
    def analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['analyst'],
            verbose=True
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task']
        )

    @task
    def analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['analysis_task']
        )

    @crew
    def crew(self) -> Crew:
        """Crea la crew para investigación financiera y creación de informes"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )