---
name: incident-evidence
description: Inspect one Kubernetes namespace and report incident evidence. Invoke explicitly with /incident-evidence <namespace>.
disable-model-invocation: true
argument-hint: <namespace>
---

Inspect namespace `$ARGUMENTS` on the dedicated lab cluster and return an evidence-based incident report.

Require exactly one namespace argument; stop and ask if it is missing.
Use context `kind-incident-lab` and kubeconfig `$HOME/tutorials/claude-code-incident-skill/.kubeconfig`. Include `--kubeconfig "$HOME/tutorials/claude-code-incident-skill/.kubeconfig"` and `--context kind-incident-lab` on every `kubectl` command. Confirm namespace exists with `kubectl --kubeconfig "$HOME/tutorials/claude-code-incident-skill/.kubeconfig" --context kind-incident-lab get namespace "$ARGUMENTS"`; stop if it does not. Query only that namespace, using `-n "$ARGUMENTS"` for namespaced resources.

List Deployments and Pods. Describe only relevant resources returned by that listing. Read recent events with `--sort-by=.lastTimestamp`. Read at most 80 trailing log lines from a relevant named Pod only when needed. Do not read Secrets or credential values. Do not use cluster-wide queries or `kubectl exec`.

Return commands and observations, with each finding tied to exact resource and output. Summarize current health. Label interpretations as hypotheses; say when evidence does not establish a cause. Do not broaden a query when output is empty. Stop after report. Do not change cluster state or edit files.

This skill provides instructions, not an access-control boundary. Existing Claude Code permissions and Kubernetes RBAC determine which commands can run. Review commands and output each time.
