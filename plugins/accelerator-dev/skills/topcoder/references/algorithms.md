# Budgets and measurement

Work two examples by hand. If the expected output disagrees, revisit the specification.
Derive time and space budgets from worst-case inputs and runtime limits. Choose the simplest algorithm that fits.

- For non-trivial loops, explain the invariant and termination. Prefer half-open `[lo, hi)` ranges.
- Guard overflow, including intermediate products in modular arithmetic. Compare approximate floats with a tolerance.
- Use integer minor units for money and integer UTC timestamps for time. Replace recursion at depths of 10,000 or more with iteration.

Before optimizing, profile a baseline and isolate the hot spot. Measure the same worst-case input after the change.
Report complexity, maximum verified input size and elapsed time. Distinguish measurements from estimates.
If the target runtime is unavailable, do not claim a production speedup.
