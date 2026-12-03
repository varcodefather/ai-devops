# Claude Code in VS Code: from prompt to working container

Use `starter/` for the exercise. `solution/` contains the actual reviewed Claude result from the video.

## Prerequisites

Python 3, Git, working Docker, VS Code and Anthropic’s official Claude Code extension. Claude Code requires an eligible Claude plan or Console account; inference runs in the cloud. Authentication is separate from these demo files.

## Follow along

Open `starter/` as your VS Code workspace, read TASK.md, then select Plan in Claude Code and ask it to inspect the files before proposing changes. Review the plan and use manual edit approvals. Compare the resulting diff against the task requirements.

Run tests in whichever folder you are using:

```sh
python -m unittest -v
```

The starter has two tests. The recorded solution has three.

## Run the solution

From `solution/`:

```sh
docker --context default build -t northstar-health .
docker --context default run -d --name northstar-health -p 127.0.0.1:18092:8000 northstar-health
docker --context default inspect --format '{{.State.Health.Status}}' northstar-health
```

Open http://127.0.0.1:18092/ and http://127.0.0.1:18092/healthz in your browser. The home page stays intact, the health route returns `{"status": "ok"}`, and `/nope` returns 404. Docker initially reports starting, then healthy after a successful probe.

```sh
docker --context default stop northstar-health
docker --context default rm northstar-health
```

## Docker settings seen in the recording

The selected Rancher Desktop context had no socket, while system Docker was active. Using `--context default` targets that daemon for one command. A stale credential helper also blocked the public base-image pull. Claude used a separate empty temporary Docker config for that public pull, leaving existing configuration intact. Diagnose your own settings rather than deleting credential configuration.

## Limits of this example

This health endpoint checks only this process’s response. It does not verify databases or upstream dependencies. Review and tests remain necessary; model output can vary.
