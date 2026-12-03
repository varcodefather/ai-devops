# Claude Code incident evidence skill

Project skill for repeatable, evidence-linked inspection of one Kubernetes namespace. It gathers current Deployment/Pod state, describes relevant resources, reads namespace events and (when needed) a bounded log tail. It does not change cluster resources. Review commands and outputs; skill instructions are not access controls.

## Files

- `.claude/skills/incident-evidence/SKILL.md` — exact skill recorded in tutorial.
- `lab/app.yaml` — initial lab Deployment and Service. Readiness path starts at `/ready`.
- `.gitignore` — keeps kubeconfig, archive and local report files out of version control.

## Prerequisites and isolated lab

Use Linux x86_64 with Git, a running Docker daemon, `kind`, `kubectl`, and authenticated Claude Code. This walkthrough uses its own single-node kind cluster; existing clusters remain untouched. The kind node image is pinned to the exact digest used for capture.

Clone the public examples and copy this lesson, including its hidden `.claude` folder, into the path expected by the skill:

```sh
git clone https://github.com/varcodefather/ai-devops.git
mkdir -p "$HOME/tutorials/claude-code-incident-skill"
cp -a ai-devops/02-incident-evidence-skill/. "$HOME/tutorials/claude-code-incident-skill/"
cd "$HOME/tutorials/claude-code-incident-skill"
```

Create the dedicated single-node cluster and write its kubeconfig only in this folder:

```sh
mkdir -p "$HOME/tutorials/claude-code-incident-skill/lab"
cd "$HOME/tutorials/claude-code-incident-skill"
export DOCKER_CONTEXT=default
kind create cluster \
  --name incident-lab \
  --image kindest/node@sha256:a1ed56cfb0e7b93589bdf97c8cd566405a265939e3620fc4f5de89adff580ae5 \
  --kubeconfig "$PWD/.kubeconfig" \
  --wait 90s
kubectl --kubeconfig "$PWD/.kubeconfig" --context kind-incident-lab apply -f lab/app.yaml
kubectl --kubeconfig "$PWD/.kubeconfig" --context kind-incident-lab -n incident-demo wait --for=jsonpath='{.status.phase}'=Running pod -l app=web --timeout=60s
```

If `nginx:alpine` is cached locally but unavailable inside the kind node, load a Linux AMD64 archive before applying the manifest:

```sh
docker image save --platform linux/amd64 -o /tmp/incident-lab-nginx.tar nginx:alpine
kind load image-archive --name incident-lab /tmp/incident-lab-nginx.tar
```

This loads the cached image into the kind node before applying the manifest. It does not change the image tag. This fallback was used for the recorded lab.

## Inspect with Claude Code

Check target before launching Claude Code. Keep both flags on every Kubernetes command:

```sh
kubectl --kubeconfig .kubeconfig --context kind-incident-lab config current-context
kubectl --kubeconfig .kubeconfig --context kind-incident-lab -n incident-demo get deploy,pods
```

Start Claude Code in this project with normal permission mode, then invoke skill manually:

```sh
claude --permission-mode default
```

```text
/incident-evidence incident-demo
```

Review proposed commands and normal permission prompts. The first recorded inspection found Deployment `web` at `0/1` available, a Running Pod at `0/1` Ready with zero restarts, and a recent `Unhealthy` event stating readiness HTTP probe returned 404. The 20-line log tail showed nginx could not open `/usr/share/nginx/html/ready` and returned 404 for kube-probe requests.

An independent query can filter recent namespace events:

```sh
kubectl --kubeconfig .kubeconfig --context kind-incident-lab -n incident-demo get events --field-selector reason=Unhealthy
```

The same command was first submitted in Claude and rejected before execution. It later ran directly in the shell, after the report correction; the captured output showed the old Pod’s Warning event and HTTP 404. The earlier `get events --sort-by=.lastTimestamp` command also ran during inspection.

## Repair separately, then reuse

After reviewing the first report, edit only the readiness path in the disposable lab manifest. The skill does not perform this change:

```sh
nvim --clean lab/app.yaml
```

In Neovim, find `path:` and change `/ready` to `/`, then save. Apply and wait for rollout:

```sh
kubectl --kubeconfig .kubeconfig --context kind-incident-lab apply -f lab/app.yaml
kubectl --kubeconfig .kubeconfig --context kind-incident-lab -n incident-demo rollout status deploy/web --timeout=60s
```

Forward the Service and check the page in browser:

```sh
kubectl --kubeconfig .kubeconfig --context kind-incident-lab -n incident-demo port-forward svc/web 18094:80
```

Open `http://127.0.0.1:18094/`. Stop port-forward with `Ctrl-C` after check.

Start a fresh normal Claude Code session and invoke the same skill again:

```sh
claude --permission-mode default
```

```text
/incident-evidence incident-demo
```

Compare new report to first. Current Pod is a new replica and Ready; namespace events can still include a Warning for the old Pod. That old event records earlier evidence, not current Pod health or full probe history. The second report correctly treats the old Pod’s original cause and full history as unknown from current resources. Its `/` probe path describes the current Deployment template; the old Pod’s spec was unavailable in that fresh session.

## Clean up

Delete only the dedicated lab cluster:

```sh
DOCKER_CONTEXT=default kind delete cluster --name incident-lab --kubeconfig .kubeconfig
```

This removes `incident-lab`, not the existing CKA cluster.

## Report review notes

The recorded first report overstated application health and probe history; a follow-up narrowed those claims without running commands. Its wording about "no scheduling or pull events" was also too broad: normal Scheduled and Pulled events existed; no such failures were shown. The fresh report placed the current probe path under its old-Pod finding. That path came from current resources, not the deleted Pod. The tutorial calls out this attribution problem. Treat these reports as examples to review, not authoritative incident records.

## References

- https://code.claude.com/docs/en/skills
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
- https://kind.sigs.k8s.io/docs/user/quick-start/
