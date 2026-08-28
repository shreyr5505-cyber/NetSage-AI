import re

def check_case(case):
    """Deterministic pre-checks for common Cisco lab faults."""
    text = (case.get("show_outputs","") + "\n" + case.get("symptom","")).lower()
    findings = []
    if "administratively down" in text or "administratively down" in text:
        findings.append("INTERFACE_SHUTDOWN")
    if "missing" in text and "encapsulation" in text:
        findings.append("ENCAPSULATION_MISSING")
    if "allowed vlan" in text and "30" in text and "vlan 30" in text:
        findings.append("TRUNK_VLAN_CHECK")
    if "no route" in text or "route points to old" in text:
        findings.append("ROUTE_PROBLEM")
    if "deny tcp" in text:
        findings.append("ACL_DENY")
    if "no ip default-gateway" in text:
        findings.append("DEFAULT_GATEWAY_MISSING")
    if "wrong default gateway" in text or "gateway" in text and "incorrect" in text:
        findings.append("GATEWAY_MISMATCH")
    if "duplicate ip" in text or "conflicting mac" in text:
        findings.append("DUPLICATE_IP")
    if "dhcp pool" in text and ("missing" in text or "no ip dhcp pool" in text):
        findings.append("DHCP_POOL_PROBLEM")
    if "ip nat outside" in text and "lacks" in text:
        findings.append("NAT_OUTSIDE_MISSING")
    if "transport input telnet" in text:
        findings.append("SSH_VTY_CONFIG")
    if "suspended" in text or "modes do not match" in text:
        findings.append("ETHERCHANNEL_MISMATCH")
    return {"status":"ERRORS_DETECTED" if findings else "NO_DETERMINISTIC_ERROR",
            "findings": sorted(set(findings))}

if __name__ == "__main__":
    sample={"symptom":"PC cannot reach Server1","show_outputs":"Gi0/0.30 is administratively down"}
    print(check_case(sample))
