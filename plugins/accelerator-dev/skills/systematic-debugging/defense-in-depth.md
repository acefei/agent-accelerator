# defense in depth

One validation = "we fixed the bug". Every layer = "the bug is impossible".

## Four layers

1. **Entry point.** Reject invalid input at the API boundary. Empty, missing, wrong type, not a directory.
2. **Business logic.** Validate the data for this operation. Required, consistent, owned.
3. **Environment guard.** Block dangerous operations in a context. Example: tests refuse `git init` outside a temp dir.
4. **Debug trace.** Log directory, cwd, environment, and stack before the risky call.

## Apply

1. Trace the bad value. Where does it start? Where is it used?
2. Map every checkpoint.
3. Add a check at each layer.
4. Test each layer. Bypass layer 1. Layer 2 must catch it.

Different paths bypass one check. Mocks bypass business logic. Platforms need guards. Debug logging finds misuse. Do not stop at one check.
