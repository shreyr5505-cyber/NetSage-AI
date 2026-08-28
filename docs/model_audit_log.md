# Responsible AI / Model Audit Log

| Case | AI result | Human action | Reason |
|---|---|---|---|
| NET-001 | Suggested interface shutdown fix | Accepted | Evidence clearly showed administratively down |
| NET-007 | Suggested trunk VLAN check | Edited | Reviewer added verification of both trunk ends |
| NET-011 | Suggested ACL correction | Edited | Reviewer restricted permit to required source/destination |
| NET-019 | Suggested static-route correction | Rejected | Lab topology had changed; stale route evidence needed re-check |
| NET-024 | Suggested guest ACL review | Edited | Reviewer preserved guest isolation and allowed only required service |

## Safety controls
- AI never deploys configuration automatically.
- Show-command evidence is displayed beside the diagnosis.
- Deterministic checks run before AI diagnosis.
- Reviewer can accept, edit, or reject every recommendation.
- Audit decisions are retained for evaluation.
