# Synthetic Cargo contract examples

All declarations here use synthetic `example/*` identities and repeated-letter
revision/digest values. They are schema-compatibility inputs, never adopted policy
pins or review approvals. A real consumer must select the actual reviewed Hygiene
commit and exact policy-file SHA-256. The library exception's `.invalid` link is
deliberately non-resolving; structural acceptance does not authenticate review.

`cases.json` defines expected owner diagnostics, not current EgoLint output.
`stale-lock/` stores inert `.fixture` files so these examples do not make Hygiene
an owned Rust project. Materialize their suffix-free names into a disposable
directory and run `cargo metadata --format-version 1 --locked --offline` under
Rust 1.85.1 to reproduce the stale-lock rejection. No dependencies or build are
needed. Keep the original files and generated inputs unchanged; never follow the
diagnostic's unlocked retry suggestion as part of this check.

The real workspace and actual synthetic failure are separately recorded in the
[native receipt](../../docs/evidence/2026-12-13-rust-cargo.json).
