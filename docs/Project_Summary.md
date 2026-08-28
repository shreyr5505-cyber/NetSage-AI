NETSAGE AI: AUTOMATED NETWORK DIAGNOSTIC PLATFORM
Project Summary

1. INTRODUCTION
NetSage AI is an AI-assisted network troubleshooting workspace designed for Cisco Packet Tracer and educational network labs. It combines deterministic validation, structured AI prompting, evidence-based diagnosis and mandatory human review.

2. PROBLEM
Network troubleshooting often requires reading large CLI outputs and identifying failures across multiple OSI layers. A language model can accelerate diagnosis but may hallucinate configuration commands. Direct automatic deployment is therefore unsafe.

3. OBJECTIVES
• Reduce troubleshooting time.
• Identify likely root causes from symptoms and show-command evidence.
• Return structured diagnostic results.
• Run deterministic checks before AI reasoning.
• Require human approval before any remediation is considered deployable.
• Record reviewer decisions for responsible-AI auditing.

4. SYSTEM ARCHITECTURE
Data Tier → Diagnostic Core → Human-in-the-Loop Gate → Audit & Logging.
Data Tier stores 30 structured cases. The diagnostic core runs Python rule checks and structured diagnosis. Streamlit provides the review dashboard. Audit logs capture accepted, edited and rejected recommendations.

5. DATASET
The project contains 30 cases covering VLAN, inter-VLAN routing, DHCP, DNS, static routing, OSPF, ACL, NAT/PAT, wireless, WAN, interface status, SSH, HSRP and EtherChannel issues.

6. AI PROMPT DESIGN
The prompt requires JSON fields: root_cause, osi_layer, confidence, evidence, next_command and fix_steps. The model is explicitly instructed not to invent CLI evidence and to request more evidence when necessary.

7. DETERMINISTIC VALIDATION
checker.py detects common issues such as administratively-down interfaces, route problems, ACL denies, duplicate IP indicators, DHCP pool problems, gateway mismatches, NAT configuration problems and EtherChannel mismatches.

8. HUMAN-IN-THE-LOOP
Every diagnosis is reviewed as Accepted, Edited or Rejected. No command is executed automatically. This is the principal safety control.

9. RESPONSIBLE AI
The audit log contains five example review cases, including accepted, edited and rejected recommendations. Reviewer corrections are treated as valuable evaluation data rather than hidden.

10. TECHNOLOGY STACK
Python 3.10+, Streamlit, Pandas, JSON, Markdown and Cisco IOS/Packet Tracer concepts.

11. EXPECTED OUTCOME
NetSage AI provides a reproducible demonstration of how modern AI can assist network engineers while deterministic checks and human oversight reduce the risk of incorrect remediation.
