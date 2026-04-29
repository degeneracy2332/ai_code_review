
from core.pr_parser import PRParser
from core.agent_manager import AgentManager
from core.patch_generator import PatchGenerator
from core.reporter import Reporter

class ReviewPipeline:
    def __init__(self):
        self.parser = PRParser()
        self.manager = AgentManager()
        self.patcher = PatchGenerator()
        self.reporter = Reporter()

    def run(self, diff_file):
        changes = self.parser.parse(diff_file)
        issues = self.manager.run_all(changes)
        patches = self.patcher.generate(issues)
        return self.reporter.generate(issues, patches)
