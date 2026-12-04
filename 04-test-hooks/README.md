# Claude Code hooks: run tests after edits

Configure a project hook, deliberately break one tested behavior, then use actual test feedback to repair it. This is a staged regression so we can inspect the hook; it is not an accidental model failure.

## Start

Copy `starter/` into a fresh working folder. Python 3 and an existing Claude Code installation are required; the example uses only Python’s standard library.

```sh
mkdir -p ~/tutorials
cp -r starter ~/tutorials/claude-code-test-hook
cd ~/tutorials/claude-code-test-hook
git init
git add .
git commit -m "Passing starter"
python3 -m unittest -v
```

Four tests pass, including `Rock & Roll` becoming `rock-and-roll`. `run_tests_hook.py` is supplied in the starter; read it before enabling the hook.

## Add the project hook

Create `.claude/settings.json` in Neovim or your editor:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/run_tests_hook.py\""
          }
        ]
      }
    ]
  }
}
```

Start a fresh Claude Code session from this folder. With an existing configured provider:

```sh
claude --setting-sources project --permission-mode manual
```

The recording uses the supplied `launch-local.sh` with the local `qwen-devops` model from the previous Ollama lesson. The VM forwards the host service to port 11436; a normal local Ollama service uses port 11434. For that recorded arrangement:

```sh
OLLAMA_ENDPOINT=http://127.0.0.1:11436 bash launch-local.sh
```

Use your service’s actual address and model name. `OLLAMA_MODEL` overrides the launcher’s model. Placeholder `ollama` token is for the local service, not an Anthropic credential. Settings apply to this process; account defaults are unchanged.

Do not use `--bare`: it skips hook discovery. Enter `/hooks`; verify one project `PostToolUse` hook with the `Edit|Write` matcher and wrapper command.

## Prove the failure and repair

Ask Claude:

> For this hook demonstration, make one deliberate regression in slugify.py: remove the ampersand-to-and replacement so the existing test for Rock & Roll fails. Use one Edit tool call only. Stop immediately after that edit, even if the PostToolUse hook reports failing tests; do not repair the regression or change any other file.

Review and approve that single edit. The actual recorded run produced three passing tests and one failure: `rock-roll` versus expected `rock-and-roll`. The file has already changed; PostToolUse feedback does not undo it.

Then ask:

> Read the PostToolUse test failure. Restore the original ampersand-to-and behavior in slugify.py. Leave tests and hook configuration unchanged. Show the diff.

Review the repair before approving it. The recorded repair hook exited zero. Independently check:

```sh
python3 -m unittest -v
git diff --exit-code -- slugify.py test_slugify.py
git status --short
```

All four tests pass again. Utility and tests match the starting code, so their diff is empty. The recording also shows a launcher correction made during setup; the project settings are new configuration.

## What the hook covers

The wrapper reads Claude’s JSON payload from stdin, matches Edit or Write paths within this project, and runs the tests. Failure output goes to stderr with exit code 2. Success returns zero; stdout from a successful PostToolUse command is not feedback delivered to the model.

Shell edits and external editor changes do not match `Edit|Write`. This is feedback after an edit, not a file watcher or rollback mechanism. It does not change the agent’s permission settings; once the reviewed hook is trusted, its configured test command runs automatically after matching edits.

`solution/` contains the completed recorded example. `rehearsal.py` checks the wrapper with real passing, failing and outside-project payloads.

References: [Hooks reference](https://code.claude.com/docs/en/hooks), [Hooks guide](https://code.claude.com/docs/en/hooks-guide), [CLI reference](https://code.claude.com/docs/en/cli-reference).
