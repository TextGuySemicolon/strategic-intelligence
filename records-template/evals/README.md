# Private eval cases

Same shape as `evals/cases/` in the method repository:

```
evals/cases/<id>/
  CASE.md
  expected.yaml
  corpus/
```

Use these for real past decisions you want to replay when the method changes. Keep them private. The public method repository's cases are synthetic on purpose.

A material change to the method is replayed against the public cases **and** every case under `evals/cases/` in this directory. Record the rubric result in the improvement proposal. "Not run" does not clear a material change.
