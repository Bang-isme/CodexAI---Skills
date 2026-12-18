# Condition-Based Waiting

Use when a test sleeps, passes locally, and fails under load or in parallel. Wait for the condition you care about.

Do not use this to hide a real timer. Debounce and throttle tests should wait for the known interval, and the comment should say why.

## Pattern

```python
start_operation()
result = wait_for(lambda: get_result(), description="operation result")
assert result is not None
```

| Need | Condition |
| --- | --- |
| Event | `lambda: events.find(type="DONE")` |
| State | `lambda: machine.state == "ready"` |
| Count | `lambda: len(items) >= 5` |
| File | `lambda: os.path.exists(path)` |

Call the getter inside the loop. A value captured before the loop stays stale.

## Implementation

```python
import time
from typing import Callable, Optional, TypeVar

T = TypeVar("T")

def wait_for(
    condition: Callable[[], Optional[T]],
    description: str = "condition",
    timeout_ms: int = 5000,
    poll_ms: int = 10,
) -> T:
    start = time.monotonic()
    timeout_sec = timeout_ms / 1000
    while True:
        result = condition()
        if result:
            return result
        if time.monotonic() - start > timeout_sec:
            raise TimeoutError(f"Timeout waiting for {description} after {timeout_ms}ms")
        time.sleep(poll_ms / 1000)
```

Poll at about 10ms. A 1ms poll burns CPU. A loop without a timeout hangs the suite. The timeout error must name the condition.

TypeScript: `await waitFor(() => getResult() != null)` with the same timeout. Do not `setTimeout` for a round number of milliseconds and hope.

## When a sleep is still honest

Wait until the triggering state is true, then sleep the known tick interval. Comment the interval (`200ms = 2 ticks at 100ms`). A bare `sleep(2)` is a guess, not a test.
