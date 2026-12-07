# condition-based waiting

Wait for the condition, not for a guessed delay.

## Use

- Test has `setTimeout`, `sleep`, or `time.sleep`? Replace it.
- Test is flaky under load? Replace it.
- Waiting for async work? Wait for the state.

Not for real timing behavior: debounce, throttle, intervals. Document why an arbitrary timeout is needed.

## Pattern

```typescript
// Bad: guess
await new Promise(r => setTimeout(r, 50));
const result = getResult();

// Good: condition
await waitFor(() => getResult() !== undefined);
const result = getResult();
```

| Wait for | Condition |
|---|---|
| event | `events.find(e => e.type === 'DONE')` |
| state | `machine.state === 'ready'` |
| count | `items.length >= 5` |
| file | `fs.existsSync(path)` |
| complex | `obj.ready && obj.value > 10` |

## waitFor

```typescript
async function waitFor<T>(
  condition: () => T | undefined | null | false,
  description: string,
  timeoutMs = 5000,
): Promise<T> {
  const start = Date.now();
  while (true) {
    const result = condition();
    if (result) return result;
    if (Date.now() - start > timeoutMs) {
      throw new Error(`Timeout waiting for ${description} after ${timeoutMs}ms`);
    }
    await new Promise(r => setTimeout(r, 10));
  }
}
```

Poll every 10ms. Always set a timeout with a clear error. Read fresh state inside the loop. No cached value.

Real timing needed? Wait for the trigger condition first. Then wait the known interval. Comment why.
