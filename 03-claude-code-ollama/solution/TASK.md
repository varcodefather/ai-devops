# Task: normalize log levels in CLI summary

Update this small standard-library Python CLI. It reads one log entry per line from standard input and prints one JSON object to standard output.

## Requirements

1. Recognize `DEBUG`, `INFO`, `WARN`, and `ERROR` as log levels, regardless of letter case.
2. Treat `WARNING` as an alias for `WARN`, regardless of letter case.
3. Ignore blank lines and unrecognized first tokens.
4. Print all four count keys in this exact order: `DEBUG`, `INFO`, `WARN`, `ERROR`. Include zero counts. Print one compact JSON line.
5. Keep the existing stdin-to-stdout CLI interface. Use only Python's standard library.
6. Run the tests with `python3 -m unittest -v`, then run `python3 app.py < sample.log` and inspect the output.

Keep change focused. Do not modify the sample log or tests to make checks pass. Review the diff before finishing.
