# Anti-Generic Patterns

Load this when an answer would still make sense if pasted into a different repository.

## The test

If the advice names no file, command, count, or failure mode from this repo, it is still generic. Rewrite it before sending.

## Failure modes

| Generic | Specific |
| --- | --- |
| "Add error handling" | "Catch Prisma `P2002` in `src/controllers/user.ts` `createUser` and return the project's error envelope" |
| "Improve test coverage" | "`POST /api/orders` has no test under `tests/`. Add one that expects 201 and one that expects the validation error" |
| "Optimize the query" | "`EXPLAIN` on `orders.user_id` is a sequential scan. Add the index the neighboring tables already use" |
| "This improves performance" | "Compare `curl -w '%{time_total}'` before and after on the endpoint you changed" |
| "Use Redis" | "Redis shares cache across instances. This app is one process: use the in-memory cache already in `src/lib/` until a second instance exists" |
| "Follow best practices" | Name the practice, the file, and the input it rejects |

## Repair moves

1. Name the artifact: path and symbol.
2. Name the command that checks it, including the expected result.
3. Name the measurement: current value and what would change.
4. Name one failure mode if that command is skipped.
5. Tie it to a file you opened, not to a framework default.

## Phrases that must gain a detail in the same sentence

| Phrase | Add |
| --- | --- |
| "ensure scalability" | current load, target load, and the bottleneck |
| "improve performance" | metric, current value, target |
| "enhance maintainability" | the duplicated or unclear symbol |
| "robust" / "proper" / "industry standard" | the failure it handles, or delete the word |
| "seamless" / "best-in-class" | the current friction and the alternative you rejected |

## Checklist

- Artifact: which file or config.
- Command: what you run.
- Failure: one realistic miss.
- Next step: the smallest edit.

Missing two of these means the answer is not done.

## Before and after

Generic: "Add caching to improve performance. Redis is the industry standard. Implement proper invalidation."

Specific: "`GET /api/products` in `src/services/product.ts` reads on every call. Cache that result for 60 seconds in the existing cache helper, invalidate it from the write handlers, and compare `curl -w '%{time_total}'` before and after. Leave `/api/categories` uncached until it shows up in a slow trace."
