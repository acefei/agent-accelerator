# root cause tracing

Bug deep in the stack? Trace backward to the original trigger. Fix at the source. Never fix where the error appears.

## Process

1. Symptom. Read the error exact.
2. Immediate cause. What code directly causes it?
3. Caller. What called that? Repeat one level up.
4. Value. What was passed? Empty, null, stale, wrong type?
5. Trigger. Where did the bad value start?

Example: `git init` in the source tree. Cause: empty `cwd`. Empty `cwd` resolves to `process.cwd()`. Trigger: test read `tempDir` before `beforeEach`. Fix: getter throws before setup. Add layer checks.

## Add stack traces

No manual trace? Instrument before the risky call:

```typescript
console.error('DEBUG git init:', {
  directory,
  cwd: process.cwd(),
  nodeEnv: process.env.NODE_ENV,
  stack: new Error().stack,
});
```

Tests: use `console.error`, not a logger. Log before the operation. Capture the full stack. Grep the output.

## Pollution

Do not know which test pollutes? Bisect with the bundled script. Keep the diagnosed project as cwd:

```bash
bash "$CLAUDE_PLUGIN_ROOT/skills/systematic-debugging/find-polluter.sh" './.test-pollution' 'src/**/*.test.ts'
```

## Rule

Trace one more level until the value starts. Fix there. Add validation at each layer. Symptom-only fix is failure.
