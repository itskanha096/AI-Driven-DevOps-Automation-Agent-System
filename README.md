# AI-Driven DevOps Automation Agent System

This project is my submission for the **Kaggle Agents Intensive – Capstone Project (Enterprise Agents Track)**.

It is a multi-agent system designed to automate DevOps workflows:
- CI/CD pipeline failure detection  
- Automated log analysis  
- Auto-remediation (simulated Ansible patch)  
- Automatic postmortem report generation  

All agents work sequentially to solve a complete incident automatically.

---

## 📌 How It Works

### 1. PipelineAgent  
Simulates a CI/CD build job with random SUCCESS/FAIL output.

### 2. LogAnalyzerAgent  
Reads the failure and identifies the root cause.

### 3. RemediationAgent  
Automatically applies the fix (mock Ansible automation).

### 4. DocAgent  
Generates a full postmortem report with timestamp.

### 5. main.py  
Controls the entire workflow using:
```python
simulate_failure_and_print()
