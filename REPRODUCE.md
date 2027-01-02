# Review evidence · Reproducibility exercise

**A test passed before a revision changed. Which claim is still supported?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/rea-atlas/tree/fa6102a6798cba4e6212a677453f68b027552f7f). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Match the reviewed commit and run identifier. Separate an observed result from a proposed check and record any untested revision.

**Boundary of the conclusion**
A result cannot be transferred to a different revision without comparison.

</details>

## Find the evidence

- [THIRD_PARTY_NOTICES.md](https://github.com/Albertito-AI/rea-atlas/blob/fa6102a6798cba4e6212a677453f68b027552f7f/THIRD_PARTY_NOTICES.md)
- [DISCLAIMER.md](https://github.com/Albertito-AI/rea-atlas/blob/fa6102a6798cba4e6212a677453f68b027552f7f/DISCLAIMER.md)
- [.github/pull_request_template.md](https://github.com/Albertito-AI/rea-atlas/blob/fa6102a6798cba4e6212a677453f68b027552f7f/.github/pull_request_template.md)

## Compare the workflow

Compare the decision above with the upstream project at a recorded revision.

Use [morluto/rea (upstream)](https://github.com/morluto/rea) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Correct decisions, number of manual lookups and time until the supporting record is found.
- **Scope** Compare the shared task only. A fork may add a companion that upstream does not supply.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
451c79668b69ec00d36fb370e84da029231fa71af2b35447678f577329db3116  THIRD_PARTY_NOTICES.md
200fed9113e41239ac91d7161db71b00669b9989307ae0e1dce404ccb73265f6  DISCLAIMER.md
b131a474f9b5c6885b7c6d44f26061c5b35d9e92f0bc06cc5858ab3b23dfd86f  .github/pull_request_template.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
