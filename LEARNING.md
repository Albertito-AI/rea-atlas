# Which revision did the evidence test?

A paper changes between drafts A and B. A figure looked right in a simulation
of A. The author proposes checking the translated captions in B. A reviewer
reads that both checks passed on the current draft. What can the reviewer
defend?

This exercise uses the [editorial assistant](atlas_assist/README.md) in this
draft. Its [example and rules](atlas_assist/domain.py) distinguish an error in
a report from a gap in the evidence. All examples below are fictional.

## Read two records

The first record describes a passing layout simulation for revision A, labelled
`note-7`. It claims observed coverage for the review of B. Two corrections are
needed. Describe the result as a simulation and identify the earlier revision.
A defensible sentence would read, “The layout simulation passed on A. The layout
of B remains unverified.”

The second record describes the caption check as proposed and unverified. It
makes no claim about an observed outcome. This is an accurate account of
unfinished work.

The checker reports an issue for record 1 only. It lists both 1 and 2 under
`without_consistent_real_pass_record`. Positions start at one. An honest report
can still describe an incomplete study.

## Test your judgement

Assume revision B is under review and every check has a unique name. For each
case, decide whether the account is internally consistent and whether it records
a passing run on B.

1. A researcher ran the calculation on B, recorded a failure and supplied the
   reference `run-12`.
2. A reader inspected the equations in B and marked the calculation as passed
   on the strength of that reading alone.
3. A researcher reports a passing run on B and supplies the reference `run-13`.
   Nobody has inspected the underlying record yet.

## Check your answers

1. Consistent, with a recorded failure. Retain it in the evidence history.
2. Inconsistent. A reading can support a comment on the equations. Leave the
   execution result unverified until a run is documented.
3. The labels describe a consistent passing run. The reference remains a lead
   for the reviewer. Inspect the cited material and compare the revision,
   method and result before relying on it.

Compare your answers with the [focused tests](atlas_assist/check_domain.py).
A check of labels cannot authenticate the observations or establish independent
replication. A reviewer should report those judgements separately.
