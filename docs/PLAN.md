# Plan

What is being done now, and what follows. The direction and each stage's exit are in the
[roadmap](ROADMAP.md#4-stages); what falls short is in the [known debt](debt.md).

## Now: paused

0.2.0 is released on Linux and people use it. Slatty waits for its turn to move onto uwui, the
interface framework that replaces Iced: that is Stage 5 here, and Stage 3 of
[uwui's roadmap](https://github.com/Slime-Corp/uwui/blob/main/docs/ROADMAP.md), which says what comes
before it. No milestone is open.

What a session may do meanwhile:

- fix a bug or a vulnerability, or do what the owner asks. In the interface, drawn by Iced, fixes only:
  the one feature the owner allowed during the pause, the
  [launch variables](adr/0044-launch-environment.md), is done, and another would need such a decision;
- keep the toolchain: Rust 1.90 is the minimum declared, and the newest stable release is taken when
  Stage 5 starts ([ADR-0039](adr/0039-rust-toolchain-review-at-resumption.md)). Updates of crates that fix
  an advisory do not wait;
- read what comes by itself: CI's run each Monday, and the
  [report of new versions](../CONTRIBUTING.md#dependencies) on the 1st of each month, whose first is due on
  2027-01-01.

Waiting for a person:

| What | Who and where |
|---|---|
| [M3.3](plan/m3.3.md): a GOG game played on Windows, one failure open | The owner reads the backups kept in the virtual machine |
| Checks on real accounts, games and a Steam Deck | [Issue 7](https://github.com/Slime-Corp/Slatty/issues/7), and the end of [compatibility.md](compatibility.md) |
| Slatty's build times, as a floor for uwui's | A machine at rest, for `scripts/compile-times.sh` ([testing.md](testing.md#build-times)) |

## Next, in this order

- **[Stage 5](plan/stage-5.md)**: the interface on uwui, released as 0.3. It opens with a framing session,
  which builds nothing.
- **Stage 6**: the Steam Deck, and packages outside NixOS (0.4).
- **Stage 8**: saves, play time and achievements that follow between machines (0.5).
- **[The rest of Stage 3](plan/stage-3.md)**: Windows (0.6), M3.3's checks first, then M3.4 to M3.8.
- **Stages 4, 10, 9 and 11**, in that order.

## Done in the stages still open

- M3.1 and M3.2: every crate builds for Windows from Linux, and the core's tests pass under Wine.
- M5.0: Iced's figures measured by one command, `slatty-measure`, for uwui's port to be compared with.
- M5.1: a cloud file sent again with the same content is no longer downloaded.
- M5.2 and M5.3: how stored formats evolve ([rules](rules/saved-data.md#stored-formats)); the game files
  the person changed are kept ([rules](rules/game-files.md#files-the-person-changed)).
- M5.4: a monthly report of new versions.

## Ideas

Not planned; the owner decides which become milestones.

- **GOG's services checked on a schedule against the real ones,** reading only: a change of GOG's (a new
  GOG Galaxy is announced for 2027) found before a person meets it. It needs a GOG account where the check
  runs.
- **The GitHub Actions that the workflows pin, told of too:** the monthly report leaves them out, and a
  pinned Action receives no fix by itself.
- **A Windows runner in CI** for the core's tests, beside Wine, which let no false failure through but is
  not Windows: NTFS's file index, renames and junctions behave as Windows does only there.
- **The window driven from outside in a headless [Yuna](https://github.com/Slime-Corp/Yuna)** (`yuna msg call`:
  keyboard, pointer, accessibility, captures), for Stage 5's end-to-end checks: nothing does it today. It
  could also replace sway in `crates/measure/src/session.rs`, but only once Iced and the port are both
  measured in it, as figures taken in another compositor do not compare.
