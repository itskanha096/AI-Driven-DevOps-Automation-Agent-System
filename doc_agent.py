# doc_agent.py
import asyncio, datetime

class DocAgent:
    async def handle(self, intent, session):
        incident = intent.get("incident")
        fix = intent.get("fix")

        ts = datetime.datetime.utcnow().isoformat()

        # Auto-generate postmortem / report
        report = {
            "title": f"Postmortem for {incident.get('build_id')}",
            "timestamp": ts,
            "summary": incident.get("summary"),
            "applied_fix": fix
        }

        await asyncio.sleep(0.2)
        return {
            "postmortem": report
        }
