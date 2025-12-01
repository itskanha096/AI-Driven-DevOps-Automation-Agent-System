# log_analyzer.py
import asyncio

class LogAnalyzerAgent:
    async def handle(self, intent, session):
        build_id = intent.get("build_id")
        
        # Simulate waiting for logs
        await asyncio.sleep(0.5)

        # Static log summary for demo
        return {
            "build_id": build_id,
            "summary": "Container failed: missing ENV VARIABLE DATABASE_URL",
            "root_cause": "missing_env_var"
        }
