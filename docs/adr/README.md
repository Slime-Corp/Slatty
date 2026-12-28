# Architecture decision records

History. The rules in force are in [docs/rules/](../rules/README.md); an ADR rules only the topics listed
here, whose page is not written yet. No new ADR is written: a decision goes to its topic's page, and the
change that first touches a topic without one writes it.

| Topic without a page | ADRs still in force |
|---|---|
| Launches: sessions, isolation, Proton builds, Comet, GOG's setup, launch variables | 0001, 0008, 0009, 0010, 0011, 0028, 0044 |
| Steam: how its games are read and played | 0013, amended by 0034 |
| Windows | 0022, 0027 |
| The interface, on Iced until Stage 5 | 0015, 0016, 0017, 0018, 0020, 0021 |
| Who owns long operations and the interface's state | 0038 |
| The quality bar, its machines and its measures | 0023, 0024, 0031, 0036, 0043; the figures are in the [roadmap](../ROADMAP.md#quality-bar) |
| Direction, stages and the pause | 0025, 0030, 0034, 0036, 0039, 0041; the stages are in the [roadmap](../ROADMAP.md#4-stages) |
| Checks, CI, the report of new versions | 0026, 0033, 0047 |
| The emblem | 0035 |

Replaced by a page: 0002 and 0032 by [outside-knowledge.md](../rules/outside-knowledge.md); 0003, 0012 and
0045 by [saved-data.md](../rules/saved-data.md); 0004, 0005, 0006, 0014, 0037 and 0040 by
[secrets-and-privacy.md](../rules/secrets-and-privacy.md); 0007, 0029 and 0046 by
[game-files.md](../rules/game-files.md). 0019 was superseded by 0038; 0042 was withdrawn.

One order changed since: 0030 has Slatty ported second onto uwui, in uwui's first stage. It is now ported
in uwui's Stage 3 ([PLAN](../PLAN.md)). The rest of 0030 holds.

What the records link to and the project no longer keeps (`measurements.md`, `history.md`, the audits) is
in Git: the links lead to its last version. The latest figures are in the
[quality bar](../ROADMAP.md#quality-bar).

## The records

An ADR records one decision: its context, the decision, the alternatives rejected and the
consequences. In the statuses below, a later decision that replaces one whole makes it `Superseded by
NNNN`; one that changes part of it, `Accepted; amended by NNNN`.

ADRs 0001 to 0022 record decisions taken before the project kept ADRs. They were written on
2026-11-04 from the design decisions of [ARCHITECTURE.md](../ARCHITECTURE.md), the code and the
documents of the time; the date of each is the day the decision was first written in the
repository, which can be a little after it was taken.

| ADR | Title | Status |
|---|---|---|
| [0001](0001-rust-with-proton-umu-and-comet-outside.md) | Rust for the whole application; Proton, umu and Comet stay external tools | Accepted |
| [0002](0002-gpl-3-0-or-later.md) | GPL-3.0-or-later | Accepted |
| [0003](0003-sqlite-through-rusqlite-behind-a-mutex.md) | The state database: SQLite through rusqlite, behind a mutex | Accepted |
| [0004](0004-tokens-only-in-the-system-keyring.md) | Tokens only in the system keyring | Accepted; amended by 0040 |
| [0005](0005-every-third-party-off-until-turned-on.md) | Every third party off until turned on; no telemetry | Accepted |
| [0006](0006-sign-in-in-the-system-browser.md) | Sign-in in the system browser, the address pasted back; no web view | Accepted |
| [0007](0007-linux-builds-from-offline-installers.md) | GOG's Linux builds from its offline installers, read file by file | Accepted |
| [0008](0008-sessions-followed-by-a-subreaper-supervisor.md) | Game sessions followed by a subreaper supervisor | Accepted |
| [0009](0009-isolation-through-umus-container.md) | Isolation through umu's container, the tools read-only through bubblewrap | Accepted; amended by 0034 and 0036 |
| [0010](0010-proton-builds-downloaded-by-slatty.md) | Proton builds downloaded by Slatty, not by umu | Accepted |
| [0011](0011-comet-supervised-beside-the-game.md) | Comet supervised beside the game, off until turned on | Accepted |
| [0012](0012-cloud-saves-decided-by-content-hashes.md) | Cloud saves decided by content hashes and per-file history, never dates | Accepted |
| [0013](0013-steam-read-from-its-files-played-through-its-client.md) | Steam's games read from its files and played through its client | Accepted; amended by 0034 |
| [0014](0014-gog-never-told-of-other-stores-games.md) | GOG never told of other stores' games | Accepted |
| [0015](0015-iced-for-the-interface.md) | Iced for the interface | Accepted; amended by 0019 and 0020 |
| [0016](0016-images-shown-from-files-at-the-size-drawn.md) | Images shown from files, made at the size drawn | Accepted |
| [0017](0017-only-the-rows-in-view-are-built.md) | Grids and long lists build only the rows in view | Accepted |
| [0018](0018-a-couch-mode-of-its-own.md) | A couch mode of its own | Accepted; amended by 0034 and 0036 |
| [0019](0019-the-interfaces-state-free-of-any-framework.md) | The interface's state free of any framework | Superseded by 0038; amended 0015 (the state leaves the Iced crate) |
| [0020](0020-gpui-set-aside-for-slime-ui.md) | GPUI tried and set aside; Slatty is the pilot of SlimeEngine's interface framework | Accepted; amends 0015 (Iced stays until slime-ui runs Slatty); amended by 0025, 0030 and 0031 |
| [0021](0021-interface-in-english-first.md) | The interface in English first | Accepted; amended by 0034 |
| [0022](0022-windows-hosts.md) | Windows hosts: one code base, built from Linux, Linux's features kept Linux's | Accepted; amended by 0034 |
| [0023](0023-a-quality-bar-close-to-what-is-measured.md) | A quality bar close to what is measured, its gaps closed in Stage 4 | Accepted; amended by 0034 and 0036 |
| [0024](0024-hardware-tiers-and-the-budgets-of-the-whole-loop.md) | Hardware tiers from a 2016 laptop, and budgets for the whole working loop | Accepted; extends 0023; amended by 0026, 0034, 0036 and 0043 |
| [0025](0025-paused-after-m3-3-until-slime-ui.md) | Slatty paused after M3.3 until slime-ui runs it; then slime-ui, Windows, packages | Accepted; amends 0020 (the work outside the interface no longer goes on meanwhile); amended by 0030, 0031, 0034 and 0041 |
| [0026](0026-ci-runs-the-checks-in-three-parts-at-once.md) | CI runs `scripts/check.sh` in three parts at once, with a Cargo cache | Accepted; amends 0024 (how the CI's budget is reached); amended by 0033 |
| [0027](0027-linux-features-refused-on-windows-not-compiled-out.md) | Linux's features refused on Windows where they start, not compiled out, until Stage 5 | Accepted |
| [0028](0028-windows-asks-before-gogs-setup-at-launch.md) | On Windows, GOG's setup runs once the person agreed, asked at launch | Accepted |
| [0029](0029-every-installed-file-flushed-on-windows.md) | On Windows every file an install writes is flushed to the disk before it takes its name | Accepted |
| [0030](0030-ported-second-onto-uwui.md) | Slatty ported onto uwui second, after the music player | Accepted; amends 0020 (no longer the pilot) and 0025 (the pause lasts until Slatty's turn; 0.3 once Stage 5's exit holds); amended by 0034, 0036, 0041 and 0044 |
| [0031](0031-iceds-figures-measured-again-during-the-pause.md) | Iced's figures measured again, by a command, during the pause | Accepted; amends 0020 (the bar is Iced's figures measured again) and 0025 (one milestone during the pause); amended by 0043 |
| [0032](0032-gpl-kept-on-a-permissive-framework.md) | GPL-3.0-or-later kept, on a framework under MIT OR Apache-2.0 | Accepted |
| [0033](0033-a-push-of-markdown-alone-checks-only-the-links.md) | A push of Markdown alone checks only the links | Accepted; amends 0026 (a fourth part, not every part in every run) |
| [0034](0034-what-slatty-is-to-become.md) | What Slatty is to become | Accepted; amends 0009, 0013, 0018, 0019, 0021, 0022, 0023, 0024, 0025 and 0030; amended by 0036 and 0038 |
| [0035](0035-slattys-emblem.md) | Slatty's emblem: its author keeps its rights; in the program at Stage 5 | Accepted |
| [0036](0036-slattys-bar-against-the-market.md) | Slatty's bar set against the market: rivals on the moments of play, a lead by family, features added | Accepted; amends 0009, 0018, 0023, 0024, 0030 and 0034 |
| [0037](0037-core-dumps-kept-off.md) | Core dumps kept off for Slatty and the programs it starts, on Linux | Accepted |
| [0038](0038-long-operations-owned-by-the-core.md) | Long operations owned by the core; the interface's state free of any framework | Accepted; supersedes 0019; amends 0034 (where the downloads' rules live); amended by 0045 |
| [0039](0039-rust-toolchain-review-at-resumption.md) | Rust toolchain review at resumption | Accepted |
| [0040](0040-secrets-in-files-when-chosen.md) | Secrets in files of their own, when the person chooses it | Accepted; amends 0004 |
| [0041](0041-data-fixes-and-a-watch-during-the-pause.md) | Data fixes and a watch for new versions during the pause; the foundations first at Stage 5 | Accepted; amends 0025 and 0030 (four milestones during the pause); amended by 0044 |
| [0043](0043-a-new-machine-for-the-high-tier.md) | A new machine for the high tier; the old figures kept as history | Accepted; amends 0024 (the high tier's machine) and 0031 (Iced measured again before the port) |
| [0044](0044-launch-environment.md) | Global and per-game launch variables during the pause | Accepted. Amends 0030 and 0041 for this editor only. |
| [0045](0045-how-stored-formats-evolve.md) | How stored formats evolve: a format in each kept file, a newer one read without being rewritten, the database copied before migrating | Accepted; amends 0038 (the database's copy before every migration, and where it is kept) |
| [0046](0046-game-files-the-person-changed.md) | A game file the person changed is copied before it is replaced, and never deleted by an uninstall | Accepted |
| [0047](0047-a-monthly-report-of-new-versions.md) | A monthly report of new versions, by a script of Slatty's own, in one GitHub issue | Accepted |
