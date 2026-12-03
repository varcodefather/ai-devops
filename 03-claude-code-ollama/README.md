# Claude Code with local Ollama

Use Claude Code with an Ollama model to fix a small Python CLI, inspect its first failed patch, and verify the correction. The exercise changes only `app.py`.

## Files

- `starter/` — original app, task, sample log, launcher, and four tests. Two tests fail until the requested behavior is implemented.
- `solution/` — captured corrected app and the same acceptance checks.

The CLI reads log entries from standard input. It counts `DEBUG`, `INFO`, `WARN`, and `ERROR`, treats `WARNING` as `WARN`, ignores blank or unknown levels, and prints compact JSON with stable key order.

## Prerequisites

- Linux with Python 3 and Git
- Ollama CLI and server using compatible, matching versions
- Claude Code CLI with third-party provider support
- A machine that can run the selected local model at the requested context

Model inference ran through the selected Ollama endpoint with Ollama cloud features disabled. Client tools and telemetry are separate from model inference.

## Clone the lesson

```sh
mkdir -p "$HOME/tutorials"
git clone https://github.com/varcodefather/ai-devops.git "$HOME/tutorials/ai-devops"
cd "$HOME/tutorials/ai-devops/03-claude-code-ollama"
```

## Create a local Ollama model

Use the Ollama CLI that targets the server you intend to use. With the standard local server, that endpoint is `127.0.0.1:11434`:

```sh
cd starter
ollama --version
ollama pull qwen3.5:4b
cat Modelfile
ollama create qwen-devops -f Modelfile
ollama list
```

The Modelfile sets `PARAMETER num_ctx 65536`. This configures Ollama's model context. Claude Code also needs to know the context size for its own accounting. The launcher sets `CLAUDE_CODE_MAX_CONTEXT_TOKENS=65536` for that process. The values match, but configure separate components.

The recording used Ollama `0.40.19` on both client and server. The earlier 0.20.2 host server rejected this model manifest. A separate setup attempt created the alias on the guest default service instead of the intended host endpoint. The final run used matching 0.40.19 versions and verified the alias on the exact endpoint before launching Claude Code; the cause of the earlier routing mistake was not isolated.

## Run the starter

The starter contains two intentional acceptance failures: case-insensitive level names and the `WARNING` alias. Other baseline checks pass.

```sh
python3 -m unittest -v
```

Start Claude Code through the process-scoped launcher. Its default endpoint is the regular local Ollama address. Override `OLLAMA_ENDPOINT` if your server uses another address. Set `OLLAMA_MODEL` to the named model created from the Modelfile:

```sh
OLLAMA_MODEL=qwen-devops bash launch-local.sh
```

The launcher uses dummy `ollama` values for the local-compatible API headers. They are placeholders, not secrets. Environment values are scoped to the launched process. `--bare` skips auto-discovered project instructions and extensions, while retaining built-in file and Bash tools. The launcher keeps Claude Code's manual permission prompts enabled. Review each requested edit or command.

Give Claude this bounded task:

```text
Read TASK.md, app.py, test_app.py and sample.log. Fix only app.py to meet TASK.md. Run the tests and sample command, then show the diff. Do not modify tests, sample, launcher or configuration.
```

Inspect the patch and test output. In the recording, the first patch mapped `WARNING` to `WARN` but skipped lowercase ordinary levels. Both new tests failed. The model corrected its patch after seeing those results; no coding hint came from the operator. Re-run the checks yourself:

```sh
python3 -m unittest -v
python3 app.py < sample.log
git --no-pager diff -- app.py
```

The captured correction changed only `app.py`: six insertions and one deletion. Four checked-in tests passed. The sample output was `{"DEBUG":1,"INFO":2,"WARN":2,"ERROR":2}`.

Three additional independent CLI inputs also passed during review:

| Input case | Expected counts |
| --- | --- |
| Mixed-case levels, known levels, and unknown `TRACE` | `DEBUG: 1`, `INFO: 1`, `WARN: 2`, `ERROR: 1` |
| Empty input | All four counts zero |
| Indented mixed-case `WARNING` and unknown `FATAL` | `WARN: 1`; other counts zero |

These cases launched the CLI with real input. They did not mock its parser.

## Check the captured solution

From the lesson directory, you can verify the recorded solution without running a model:

```sh
cd solution
python3 -m unittest -v
python3 app.py < sample.log
```

## Recording setup note

For screen capture, Claude Code and the checkout ran in a Linux VM. A private SSH loopback forward connected the VM to an isolated host Ollama server on `127.0.0.1:11436`; the usual desktop Ollama service on `127.0.0.1:11434` remained separate. Model inference ran on the host GPU. The VM did not receive GPU passthrough. The recorded host reported the model loaded on 100% GPU at the configured context, using 5.7 GB. That is evidence from this host and run, not a performance or hardware guarantee.

The first coding turn took about 100 seconds in the local log. The video shortens this wait; it is not a benchmark.

## References

- [Ollama Claude Code integration](https://docs.ollama.com/integrations/claude-code)
- [Ollama local FAQ](https://docs.ollama.com/faq)
- [Claude Code model configuration](https://code.claude.com/docs/en/model-config)
- [Qwen 3.5 4B on Ollama](https://ollama.com/library/qwen3.5:4b)
