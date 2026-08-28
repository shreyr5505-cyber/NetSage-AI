# NetSage AI — Automated Network Diagnostic Platform

## Quick demo
```bash
pip install -r requirements.txt
streamlit run src/app.py
```

The project works in offline demo mode without an API key. For a genuine live Claude demonstration, set `ANTHROPIC_API_KEY` and run the app again. The application keeps the human approval gate even when Claude is used.

## Project contents
- `data/cases.csv` — 30 troubleshooting cases
- `data/system_config.json` — system configuration
- `prompts/diagnose_prompt.md` — structured AI prompt
- `src/checker.py` — deterministic validation
- `src/engine.py` — orchestration/offline demo diagnosis
- `src/claude_adapter.py` — optional live Claude integration
- `src/app.py` — Streamlit dashboard and human review gate
- `docs/model_audit_log.md` — responsible-AI review examples
- `docs/Project_Summary.docx` — project summary
- `docs/Demo_Script.md` — 7-minute presentation flow
- `docs/Individual_Contribution_Summary.txt` — contribution template

## Safety
No configuration command is automatically deployed. Every recommendation is presented for human approval/edit/rejection.

## GitHub Repository
https://github.com/shreyr5505-cyber/NetSage-AI
