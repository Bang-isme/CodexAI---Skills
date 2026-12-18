# Defense-in-Depth Validation

Use after the source of a bad value is known. Do not add four checks because a template has four layers.

## Rule

Add a check at the trust boundary that first accepts the value. Add another check only where a different caller can bypass the first one. A debug log is for the next investigation, not a fourth copy of the same `if`.

## Layers, in the order you actually need them

1. Entry. Reject an empty path, a missing id, or a payload that violates the contract. This is the usual fix.
2. Business rule. Use it when a value can pass entry validation and still be illegal for this operation (a directory that exists but is not a project).
3. Environment guard. Use it when a dangerous action must refuse a context, such as `git init` outside the temp dir while `TESTING=1`.
4. Debug log. Use it when you still cannot see which caller sends the bad value. Log the argument and the stack before the call. Remove it when the cause is fixed, or keep one line if the operation is destructive.

## Environment guard

```python
import os
import tempfile

def git_init(directory: str) -> None:
    if os.environ.get("TESTING") == "1":
        tmp_dir = os.path.realpath(tempfile.gettempdir())
        real_dir = os.path.realpath(os.path.abspath(directory))
        try:
            inside = os.path.commonpath([tmp_dir, real_dir]) == tmp_dir
        except ValueError:
            inside = False
        if not inside:
            raise RuntimeError(f"Refusing git init outside temp dir during tests: {directory}")
```

`startswith` is the wrong check: a sibling path can share the temp prefix. `commonpath` is the containment test.

## After adding a check

Write the bypass you are afraid of as a test: call the second entry point with the bad value and expect the rejection. If you cannot name that second entry point, do not add the second check.
