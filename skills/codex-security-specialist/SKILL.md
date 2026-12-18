---
name: codex-security-specialist
description: Use for security review, audit, hardening, compliance, DevSecOps, network, infrastructure, or application security with focused references.
load_priority: on-demand
---

## TL;DR
Open one defensive reference for the domain the task named. Ceiling is four, and only with a second named concern. Do not load attack procedures. Do not add a control the repo did not justify.

# Security Specialist

## When
Hardening, review, compliance, secrets, headers, TLS, IAM, containers, or a failing security check on a system the user operates. `$codex-security-specialist`, or `codex-domain-specialist` handing off a security change.

Exploit steps, payloads, bypasses, scan evasion, and unauthorized access are out of scope. Do not open a reference to answer them. Say what the defensive control is, or refuse.

## Load
1. Name the one primary file below and read that file only.
2. A second file is allowed when the user named that second concern, a secret is already exposed in the repo, or a production deploy needs the TLS doc. Stop at four.
3. State the file you opened. Do not list the files you skipped.
4. Starters in `starters/` are opt-in. Open one only when the user asked for that artifact. Do not paste a firewall, Vault, or test checklist by default.

| Signal in the task | Open |
| --- | --- |
| TCP/IP, subnet, CIDR, ports | `references/network-fundamentals.md` |
| firewall, security group, ingress, egress | `references/firewall-rules.md` |
| VPN the user operates | `references/vpn-tunneling.md` |
| DNS, DNSSEC, SPF, DKIM, DMARC | `references/dns-security.md` |
| TLS, HTTPS, certificate chain | `references/ssl-tls-certificates.md` |
| SSH, users, sudo, OS permissions | `references/linux-hardening.md` |
| secrets, rotation, vault, KMS | `references/secret-management.md` |
| container image, Kubernetes policy | `references/container-security.md` |
| AWS IAM, VPC, S3 | `references/cloud-security-aws.md` |
| app bug class already in this repo (injection, XSS, SSRF, authz) | `references/owasp-top10-deep.md` |
| SAST, DAST, SCA, security CI | `references/devsecops-pipeline.md` |
| which scanner to run in CI | `references/sast-dast-sca.md` |
| Terraform or cloud template | `references/iac-security.md` |
| dependency provenance, SBOM | `references/supply-chain-security.md` |
| incident on a system they operate | `references/incident-response.md` |
| logs they already collect | `references/siem-log-analysis.md` |
| STRIDE or a design review | `references/threat-modeling.md` |
| algorithm choice, hashing, key storage | `references/cryptography-guide.md` |
| internal CA, mTLS they asked to configure | `references/pki-certificates.md` |
| ISO 27001 | `references/iso27001-checklist.md` |
| GDPR | `references/gdpr-compliance.md` |
| SOC 2 | `references/soc2-checklist.md` |
| zero trust, and only if they asked for that design | `references/zero-trust-architecture.md` |
| DDoS or rate limit on their edge | `references/ddos-mitigation.md` |
| API authz, object-level access | `references/api-security-advanced.md` |
| zones or network policy they asked to design | `references/network-segmentation.md` |
| audit report structure | `references/security-audit-framework.md` |

Do not open `references/pentest-methodology.md`, `references/vulnerability-scanning.md`, or `references/ids-ips-patterns.md` for this skill. A defensive review uses `threat-modeling.md` or the fix side of `owasp-top10-deep.md`. From OWASP notes, report the impact and the fix. Do not copy a vulnerable sample into the repo or the reply.

## Judgment
Least privilege. Fail closed. Match the control to the asset and the evidence in the repo.

Adding WAF, SIEM, mTLS, Vault, Kubernetes policy, zero trust, or a compliance program requires all three lines: `Threat/risk addressed`, `Why simpler control is insufficient`, `Operational owner/cost`.

Use placeholders for secrets. If a fact is uncertain, write `VERIFY:` and the check that would settle it. Name the existing control in the repo before proposing a new one.
