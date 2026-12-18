# Workflow: Create

Use for a new feature inside an authorized request. Follow `references/workflow-routing-contract.json`. Ask only when a material decision has no safe default or a risk boundary needs authorization.

## Default

1. Read the files to change and grep their callers.
2. If this change crosses a producer/consumer boundary, write the `SILC-###` seam (route, DTO, error envelope, or schema) before editing the consumer.
3. Implement the smallest complete slice. Use `$tdd` when behavior changes.
4. Run the command that proves that slice.

A one-concern feature stops here. Do not run the advisory script chain below.

## Deep

Use when the change is multi-domain, edits a shared module, or `.codex/specs/` already exists.

1. Read 4-Tier memory when `.codex/` exists.
2. Run `reuse_map.py` before copying a helper, and `predict_impact.py` before editing a shared file.
3. Lock `AC-###` and the `SILC-###` seams this feature crosses. Implement Contract, then Producer, then Consumer.
4. Walk `../../codex-reasoning-rigor/references/precision-ladder.md`. Apply the Caller-Grep Rule on a shared function. Record a deliberate ceiling as `shortcut: <ceiling>, <when to upgrade>`.
5. Run `check_spec.py` when a spec exists, and `$visual-gate` when the UI changed.
6. Write back a decision or a role doc only when this change created an architectural tradeoff or edited that contract.

## Exit

- The proving command was run and matches the claim.
- Each `SILC-###` seam in this change was verified, or the change has no seam.
- The edit stayed inside the requested scope.

## Escalate

Security findings, a schema or API change with no consumer owner, or a blast radius larger than the files you listed.
