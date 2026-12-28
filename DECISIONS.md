# Plugin Marketplace decisions

Draft for the historical review pilot. Use the topic heading as the permanent link. The reports contain the trial details.

## Skill selection and partial file reads

**2026-12-28 · Adopted** — Record answer quality independently of command evidence. Keep verified prefixes separate from full reads in the [trace checker](evaluations/host_cases.py). Counting only full reads hid genuine access to part of the instructions.

- **Current.** A correct answer cannot establish skill selection. A file read shows access but cannot establish that the model followed the guidance.
- **Conditional.** The [routing pilot](evaluations/routing.md#what-the-traces-establish) verified numbered prefixes against the tested CLI installations. The [trace controls](evaluations/test_lab.py) accept an exact requested prefix and reject a truncated full-file command. Desktop restart behavior remains unverified.
- **Reconsider when** a host changes its trace format or exposes stronger selection evidence. Check a verified read, an identical file at another path and a failed read before interpreting new traces. Preserve earlier results under their original definitions.
