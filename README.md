# AI Log Analysis & Incident Management
A practical demo of using simple NLP to summarize logs and auto-create incident tickets (locally simulated).
This repo is intentionally compact and focuses on explainability.

## Highlights
- Parser that ingests application logs and extracts error contexts
- Small NLP summarizer using simple heuristics + TF-IDF to pick representative log lines
- Integration script to create a formatted incident JSON that can be pushed to Jira/PagerDuty (simulated)

## Local run
1. Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```
2. Create sample logs and run:
```bash
python src/generate_logs.py
python src/analyze_logs.py logs/sample.log
```
3. Output: `out/incident_*.json` with summary and suggested runbook steps.

## Files
- `src/analyze_logs.py` — main analyzer
- `src/generate_logs.py` — synthetic log generator
- `src/create_incident.py` — formats JSON for ticketing systems
