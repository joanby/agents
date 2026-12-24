from crewai import LLM, Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task



def gpt(agent_config):
    """CrewAI envía `stop`, que GPT-6 solo admite sin razonamiento."""
    return LLM(model=agent_config["llm"], reasoning_effort="none", allowed_openai_params=["reasoning_effort"])


class Claude(LLM):
    """Claude no admite que la conversación termine en un turno del asistente (pasa al usar herramientas)."""

    def _format_messages_for_provider(self, messages):
        messages = super()._format_messages_for_provider(messages)
        if messages[-1]["role"] == "assistant":
            messages = [*messages, {"role": "user", "content": "Continue."}]
        return messages


@CrewBase
class EngineeringTeam():
    """Tripulación de Ingenieros"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def engineering_lead(self) -> Agent:
        return Agent(
            config=self.agents_config['engineering_lead'], llm=gpt(self.agents_config['engineering_lead']),
            verbose=True,
        )

    @agent
    def backend_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['backend_engineer'], llm=Claude(model=self.agents_config['backend_engineer']['llm'], max_tokens=16000),
            verbose=True,
            allow_code_execution=True,
            code_execution_mode="safe",  # Uses Docker for safety
            max_execution_time=240, 
            max_retry_limit=5 
        )
    
    @agent
    def frontend_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['frontend_engineer'], llm=LLM(model=self.agents_config['frontend_engineer']['llm'], max_tokens=16000),
            verbose=True,
        )
    
    @agent
    def test_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['test_engineer'],
            verbose=True,
            allow_code_execution=True,
            code_execution_mode="safe",  # Uses Docker for safety
            max_execution_time=240, 
            max_retry_limit=5 
        )

    @task
    def design_task(self) -> Task:
        return Task(
            config=self.tasks_config['design_task']
        )

    @task
    def code_task(self) -> Task:
        return Task(
            config=self.tasks_config['code_task'],
        )

    @task
    def frontend_task(self) -> Task:
        return Task(
            config=self.tasks_config['frontend_task'],
        )

    @task
    def test_task(self) -> Task:
        return Task(
            config=self.tasks_config['test_task'],
        )   

    @crew
    def crew(self) -> Crew:
        """Crea la tripulación de ingenieros"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )