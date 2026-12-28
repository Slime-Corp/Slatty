# What is known of GOG and Epic, and code taken elsewhere

Concerns: `docs/gog-integration.md`, `docs/epic-integration.md`, `docs/compatibility.md`,
`crates/core/src/auth.rs`, `crates/core/src/galaxy.rs`, `crates/core/src/library.rs`,
`crates/core/src/patches.rs`, `crates/core/src/patches`, `crates/core/src/installer/linux.rs`,
`crates/core/src/offline.rs`, `crates/core/src/cloud/transport.rs`, `crates/core/src/epic`,
`crates/core/src/http.rs`, `deny.toml`, `LICENSE`

Neither store documents its services: all that Slatty knows of them was found by others or by observing.
A guess taken for a fact ends in a lost save or a broken game.

- **"Verified" means checked against the real service.** A test on a simulated one never justifies a line
  in [compatibility.md](../compatibility.md), nor a "Verified" in
  [gog-integration.md](../gog-integration.md) or [epic-integration.md](../epic-integration.md): there it
  is "Implemented".
- **Each behaviour of a store has its source** beside it on its integration page: a project, a capture, an
  observation with its date. What nobody knows is said to be unknown.
- **A change to a request, or to how an answer is read, changes that page in the same commit.**
- **A service on the network, whosever it is, sits behind a trait, with a fake in memory** (`ContentSource`,
  `CloudTransport`, `ChunkSource`…), so that tests ask for no account and no network. A new one does too.
- **Checks on the real services use the commands that only read,** listed in
  [AGENTS.md](../../AGENTS.md#never-without-the-owners-go-asked-each-time); the others wait for the
  owner's go, each time.
- **Test data is visibly fake:** `[FAKE]` titles, made-up ids; never a real account, token or save.
- **Slatty is GPL-3.0-or-later** (owner), so that it can build on the code of heroic-gogdl and Heroic,
  both GPL-3.0. Refused: a permissive licence, uwui's included, which would forbid it.
- **Code taken from another project names it where it stands,** with its licence. Code without a licence
  is never copied.
- **Code comes from uwui with its notice, and does not go there:** its author would have to put it under
  uwui's licence, and never can when it derives from GPL code.
- **A dependency's licence is one that `deny.toml` allows,** checked by `cargo deny` in
  `scripts/check.sh`.
