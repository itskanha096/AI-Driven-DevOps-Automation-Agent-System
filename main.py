# main.py
import asyncio
from pipeline_agent import PipelineAgent
from log_analyzer import LogAnalyzerAgent
from remediation_agent import RemediationAgent
from doc_agent import DocAgent
import json

pipeline = PipelineAgent()
log_analyzer = LogAnalyzerAgent()
remediator = RemediationAgent()
doc_agent = DocAgent()

async def run_incident_flow():
    p = await pipeline.handle({"job":"demo-job"}, {})
    if p["status"] == "SUCCESS":
        return {"pipeline": p}
    la = await log_analyzer.handle({"build_id": p["build_id"]}, {})
    fix = await remediator.handle({"root_cause": la["root_cause"]}, {})
    report = await doc_agent.handle({"incident": la, "fix": fix}, {})
    return {"pipeline": p, "analysis": la, "remediation": fix, "report": report}

def simulate_failure_and_print():
    result = asyncio.run(run_incident_flow())
    print(json.dumps(result, indent=2))
    return result

if __name__ == "__main__":
    simulate_failure_and_print()
