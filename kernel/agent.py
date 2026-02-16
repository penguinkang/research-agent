"""
Sub-agent launcher to spawn isolated worker processes.
"""
import subprocess
from typing import List


class SubAgentLauncher:
    """
    Responsible for launching sub-agent processes for isolated tasks.
    """
    def __init__(self, agent_cmd: List[str] = None):
        # Default command to invoke a sub-agent (same binary)
        self.agent_cmd = agent_cmd or ["openclaw", "spawn"]

    def launch(self, task: str, label: str = None):
        """
        Launch a sub-agent with the given task and optional label.
        Returns the subprocess.Popen handle.
        """
        cmd = self.agent_cmd + ["--task", task]
        if label:
            cmd += ["--label", label]
        # Note: In production, handle logging, env, timeouts
        return subprocess.Popen(cmd)
