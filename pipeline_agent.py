# pipeline_agent.py
import random, asyncio

class PipelineAgent:
    async def handle(self, intent, session):
        job = intent.get("job", "demo-job")
        build_id = f"build-{random.randint(1000,9999)}"
        
        # 60% chance failure, 40% success
        status = "FAIL" if random.random() < 0.6 else "SUCCESS"
        
        await asyncio.sleep(0.5)
        return {
            "job": job,
            "build_id": build_id,
            "status": status
        }
