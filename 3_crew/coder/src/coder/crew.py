from crewai import LLM, Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task



def gpt(agent_config):
    """CrewAI envía `stop`, que GPT-6 solo admite sin razonamiento."""
    return LLM(model=agent_config["llm"], reasoning_effort="none", allowed_openai_params=["reasoning_effort"])


@CrewBase
class Coder():
    """Crew Programador"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    # Instalación en un solo clic para Docker Desktop:
    #https://docs.docker.com/desktop/

    @agent
    def coder(self) -> Agent:
        return Agent(
            config=self.agents_config['coder'], llm=gpt(self.agents_config['coder']),
            verbose=True,
            allow_code_execution=True,
            code_execution_mode="safe",  # Usa Docker para seguridad
            max_execution_time=30, 
            max_retry_limit=5 
    )


    @task
    def coding_task(self) -> Task:
        return Task(
            config=self.tasks_config['coding_task'],
        )


    @crew
    def crew(self) -> Crew:
        """Crea la Crew Programador"""


        return Crew(
            agents=self.agents, 
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
