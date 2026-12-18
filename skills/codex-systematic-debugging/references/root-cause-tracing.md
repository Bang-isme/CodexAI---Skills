# Root Cause Tracing

Use when the frame that throws is not the frame that created the bad value.

## Steps

1. Quote the symptom: error text, file, line.
2. Name the expression that produced it (the immediate cause).
3. Walk one caller up. Record the argument that was passed.
4. Repeat until the value is born: a missing env var, an empty fixture, a default, or a caller that skipped a step the production path performs.
5. Fix that source. Then add a check only where another caller can still bypass it. See `defense-in-depth.md`.

Do not patch the line that merely noticed the bad value.

## When you cannot see the caller

Log before the dangerous call, not after it fails. Include the argument, cwd, and a stack. In tests, use `print` or `console.error`. A logger is often silenced.

```bash
python -m pytest tests/ -s 2>&1 | grep "DEBUG "
```

Read the stack for the test file and the argument that repeats.

## Which test pollutes state

Bisect. Run files one at a time until the artifact appears. The first file that creates it is the polluter. Fix that file's setup, not the later test that happened to notice.

```bash
for test_file in tests/test_*.py; do
  python -m pytest "$test_file" -x || break
done
```

On PowerShell, loop the same way: one file, stop at the first failure or the first polluted artifact.

## Worked trace

Symptom: `git init` runs in the source tree.

1. `git init` uses `process.cwd()` because `projectDir` is empty.
2. The session stored `tempDir: ''` before `beforeEach`.
3. Production bootstrap fills the directory. The test path does not.

Fix the empty value at setup. A guard in `git init` is extra, and only if another caller can still pass an empty directory.
