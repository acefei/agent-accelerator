# Edge cases and independent tests

Trace the smallest failing input by hand. For a parser that drops a trailing field, `a,` should produce two fields. Check empty and quoted inputs too.

Pick relevant boundaries: empty, single and maximum sizes; minimum, maximum, zero and negative values; all-equal values, duplicates, ties, sorted and reverse order; disconnected graphs.

For non-trivial algorithms, write a slow test-only oracle independent of the implementation and its helpers.
Compare on edge cases and seeded random inputs. Print the seed and shrink any failure.
Check the reduced example by hand before changing either implementation.
