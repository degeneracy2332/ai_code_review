
from agents.syntax_agent import SyntaxAgent
from agents.logic_agent import LogicAgent
from agents.performance_agent import PerformanceAgent
from agents.security_agent import SecurityAgent
from agents.llm_agent import LLMAgent

class AgentManager:
    def __init__(self):
        self.agents=[
            SyntaxAgent(),
            LogicAgent(),
            PerformanceAgent(),
            SecurityAgent(),
            LLMAgent()
        ]

    def run_all(self, changes):
        results=[]
        for file, diff in changes.items():
            for agent in self.agents:
                results.extend(agent.analyze(file,diff))
        return results
