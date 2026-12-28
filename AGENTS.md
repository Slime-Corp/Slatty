# AGENTS.md

Rules for AI agents working on Slatty. [CONTRIBUTING.md](CONTRIBUTING.md) applies to every change too.

## What it is

- A native Linux launcher for GOG games: Rust (edition 2024, 1.90 or newer), an [Iced](https://iced.rs)
  0.14 interface, GPL-3.0-or-later. Its library also shows Steam's and Epic's games, games added by hand
  and emulated games.
- It handles people's accounts, saves and disks, through services that GOG and Epic do not document:
  **safety comes before features**.
- 0.2.0 is released and used. Slatty is paused until its interface moves onto uwui, the framework that
  replaces Iced ([PLAN](docs/PLAN.md)): Iced gets fixes only, and no other framework comes in.

## Read

- First, [docs/PLAN.md](docs/PLAN.md): what is being done, and what may be done meanwhile.
- Before touching a file, the pages of rules it falls under: `python3 scripts/rules.py <path>`, and those of
  the topics that the change brings, such as privacy for a new web site. A topic without
  a page is ruled by the ADRs that [docs/adr/README.md](docs/adr/README.md) names; the others are history.
- Before `crates/core/src/cloud`: [docs/cloud-saves.md](docs/cloud-saves.md). Before launches, Comet, the
  environment or the tests that run Proton: the
  [known pitfalls](docs/ARCHITECTURE.md#known-pitfalls).
- When planning: [docs/ROADMAP.md](docs/ROADMAP.md) (direction, stages, quality bar).
  [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) is the map of the code, [docs/debt.md](docs/debt.md) what is
  known to fall short.

## Commands

```sh
nix develop -c scripts/check.sh --fast              # before each commit; says what it skips
nix develop -c scripts/check.sh                     # everything, as CI runs it
nix develop -c cargo build --workspace              # last: people run target/debug/slatty-gui
nix develop .#windows -c cargo check --workspace    # the Windows build, from Linux
```

[docs/testing.md](docs/testing.md) has where tests live, their fakes, the benchmarks, the throwaway profile,
and the tests that need real Proton, Comet or bubblewrap: run those of the area you change.

## Never without the owner's go, asked each time

- **Act on their accounts.** `slatty install`, `installers --download` (gigabytes), `cloud sync` (writes
  saves on both sides), `achievements --unlock/--clear` (a public profile), `launch` (play time). Check with
  read-only commands: `cloud status`, `install --info`, `installers <id>`, `update --check`,
  `library list`. Steam and real installations:
  [CONTRIBUTING.md](CONTRIBUTING.md#real-accounts-and-installations).
- **Handle secrets.** Never ask for, print or copy a password, a token or the sign-in address. Never read
  the keyring. The person signs in, in their browser.
- **Touch real user data.** Tests use `Dirs::under(<temporary folder>)` and `Db::in_memory()`, never
  `Dirs::from_system()`. Never edit or delete under `~/.local/share/slatty`, `~/.cache/slatty`,
  `~/.config/slatty`, a game folder or a Wine prefix. The program runs on a
  [throwaway profile](docs/testing.md#the-application-at-10000-games).
- **Publish.** No tag, release or registry upload, no pull request or comment on anyone else's repository.
- **Add a dependency.** Prefer the standard library or a crate in `Cargo.lock`; justify a new one, and audit
  after adding or updating one ([CONTRIBUTING.md](CONTRIBUTING.md#dependencies)).

## Rules everywhere

- **`slatty-core` holds all behaviour,** for the command line and the interface: no interface code, typed
  errors (`error::Error`) and events. The words a person reads are the front ends'.
- **`slatty-app`, the interface's state, builds without Iced;** `slatty-gui` draws it. Nothing slow runs on
  the interface's thread; its conventions are in
  [ARCHITECTURE.md](docs/ARCHITECTURE.md#interface).
- **A long operation takes a `CancellationToken`** and reports its progress through a callback. Heavy work
  runs at the lowest priority (`fsutil::in_background`).
- **The library stays fluid at 10,000 games:** a change to the library or the Achievements page is measured
  with `library_at_10000_games` against a 16 ms frame, never on a small library, and scrolling in the real
  application ([how](docs/ARCHITECTURE.md#staying-fluid-at-10000-games)).
- **On uwui, the interface holds no line for one platform:** what differs lives in the core's `platform`
  module.
- **What someone else will meet is tested:** new behaviour where practical, always what writes or deletes a
  person's data. A bug fix starts with a failing test.
- **Edit Rust with an editor tool,** never with `sed` or `perl`.

## Done means

- `scripts/check.sh` passes, here or in CI, and CI is green after the push to `main`.
- The program ran on a throwaway profile and behaved as expected, when the change can be seen in it.
- The budgets it touches are measured and met; the new figures are in the
  [quality bar](docs/ROADMAP.md#quality-bar).
- The documents it makes wrong are corrected in the same commit
  ([which one holds what](CONTRIBUTING.md#documentation)), the PLAN among them.
- A check against GOG, Steam, Epic or Windows that was not run for real is said so.

## Stop and ask

Before a decision that is the owner's and that no rule covers, a request that goes against the roadmap, a
rule marked `(owner)` or an ADR still in force, a plan that turns out wrong, a milestone larger than expected, or a task that needs
something out of its scope. Never work around a problem to go on.
