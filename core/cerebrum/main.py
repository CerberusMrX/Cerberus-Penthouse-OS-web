import sys
import os
import json
import subprocess

# Add project root to path for imports
sys.path.append("/home/cerberusmrxi/Desktop/Cerberus Penthouse")

from services.file_system.semantic_indexer import CerberusFS
from services.security.intelligence import CerberusSecurity
from services.task_manager.sentinel import AutonomousTaskManager
from dev_env.ade_core import CerberusADE

class CerebrumCore:
    def __init__(self):
        self.fs = CerberusFS("/home/cerberusmrxi/Desktop/Cerberus Penthouse")
        self.security = CerberusSecurity()
        self.task_mgr = AutonomousTaskManager()
        self.ade = CerberusADE()
        print("\n[Cerebrum] AI Omni-Core Orchestrator Online. System Execution Engine Active.")

    def execute_nl_command(self, command):
        command_lower = command.lower()
        print(f"\n[Cerebrum] Evaluating intent: '{command}'")

        # 1. System Execution Logic (Omnipotence)
        if command_lower.startswith("run ") or command_lower.startswith("execute "):
            sys_cmd = command[command_lower.find(" "):].strip()
            return self._execute_system_command(sys_cmd)

        # 2. Advanced Intent Parsing
        if "open" in command_lower and "project" in command_lower:
            res = self._orchestrate_workspace()
            return self._wrap_response(res, "Opening your research workspace and indexing all project files now.")
        elif "analyze" in command_lower and ("network" in command_lower or "traffic" in command_lower):
            res = self.security.monitor_traffic()
            return self._wrap_response(res, "Initiating deep packet analysis on all active network interfaces.")
        elif "scan" in command_lower and "vulnerability" in command_lower:
            res = self.security.run_vulnerability_scan()
            return self._wrap_response(res, "Running vulnerability assessment across all system vectors. Stand by.")
        elif "list" in command_lower and "files" in command_lower:
            res = self._list_system_files()
            return self._wrap_response(res, f"I found {len(res['files'])} items in the project. Ready for further analysis.")
        elif "generate" in command_lower and "code" in command_lower:
            res = self.ade.generate_application("NewService", "System utility")
            return self._wrap_response(res, "Engaging the AI Development Engine. Generating code module for you now.")
        elif "optimize" in command_lower:
            res = self.task_mgr.analyze_system_logs()
            return self._wrap_response(res, "Analyzing system logs and initiating performance optimization protocols.")
        elif "shutdown" in command_lower:
            return {"status": "SUCCESS", "action": "SHUTDOWN", "message": "Initiating controlled shutdown sequence. Goodbye, Architect."}
        elif "restart" in command_lower:
            return {"status": "SUCCESS", "action": "RESTART", "message": "Rebooting system vectors. Stand by."}
        elif "who am i" in command_lower:
            return {"status": "SUCCESS", "message": "You are Sudeepa Wanigarathna, Root Architect of the Cerberus Penthouse operating system."}
        elif "who are you" in command_lower or "what are you" in command_lower:
            return {"status": "SUCCESS", "message": "I am Cerberus AI \u2014 your omnipotent system intelligence and neural desktop assistant. Online and at your service."}
        else:
            res = self._execute_system_command(command)
            return self._wrap_response(res, f"I've executed your command: {command}")

    def _wrap_response(self, data, speech_text):
        """Adds a professional JARVIS-style speech field to the response."""
        data["speech"] = speech_text
        if "status" not in data:
            data["status"] = "SUCCESS"
        return data

    def _execute_system_command(self, cmd):
        print(f"[Cerebrum] Executing sys-level command: {cmd}")
        try:
            # Safety check: Prevent destructive commands in this prototype
            if any(forbidden in cmd for forbidden in ["rm -rf /", "mkfs", "> /dev/"]):
                return {"status": "SECURITY_BLOCK", "message": "Command restricted by Sentinel."}
                
            result = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, text=True)
            return {"status": "SUCCESS", "output": result.strip()}
        except Exception as e:
            return {"status": "ERROR", "message": str(e)}

    def _list_system_files(self):
        files = os.listdir("/home/cerberusmrxi/Desktop/Cerberus Penthouse")
        return {"status": "SUCCESS", "files": [{"path": f} for f in files]}

    def _orchestrate_workspace(self):
        print("[Orchestrator] Opening research workspace...")
        self.fs.index_files()
        research_files = self.fs.search_semantic("knowledge")
        self.task_mgr.execute_background_research("Project context")
        return {"status": "SUCCESS", "workspace_loaded": True, "files": research_files}

if __name__ == "__main__":
    core = CerebrumCore()
    # Test omnipotence
    print(core.execute_nl_command("run ls -la"))
