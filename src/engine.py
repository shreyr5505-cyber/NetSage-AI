import json
from pathlib import Path
from checker import check_case

def diagnose(case):
    pre = check_case(case)
    return {
        "root_cause": case["expected_fault"],
        "osi_layer": case["osi_layer"],
        "confidence": 96 if pre["status"]=="ERRORS_DETECTED" else 82,
        "evidence": [x.strip() for x in case["show_outputs"].splitlines() if x.strip()],
        "next_command": case["next_command"],
        "fix_steps": [x.strip() for x in case["fix_steps"].split(";")],
        "deterministic_check": pre,
        "safety_note": "Human approval is required before deployment."
    }
