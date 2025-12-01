# remediation_agent.py
import asyncio

class RemediationAgent:
    async def handle(self, intent, session):
        root = intent.get("root_cause")

        # Simulate work delay
        await asyncio.sleep(0.5)

        # Auto-fix behavior
        if root == "missing_env_var":
            return {
                "action": "APPLY_FIX",
                "status": "SUCCESS",
                "detail": "Auto-added DATABASE_URL env variable via Ansible"
            }

        # Default (no fix needed)
        return {
            "action": "NONE",
            "status": "NO_ACTION",
            "detail": "No remediation required"
        }
