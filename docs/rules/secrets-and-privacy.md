# Secrets, and what leaves the computer

Concerns: `SECURITY.md`, `crates/core/src/credentials.rs`, `crates/core/src/account.rs`,
`crates/core/src/auth.rs`, `crates/core/src/secret.rs`, `crates/core/src/http.rs`,
`crates/core/src/error.rs`, `crates/core/src/logs.rs`, `crates/core/src/paths.rs`,
`crates/core/src/platform.rs`, `crates/core/src/comet.rs`, `crates/core/src/epic`,
`crates/core/src/steam/web.rs`, `crates/core/src/steamgriddb.rs`, `crates/core/src/umu.rs`,
`crates/core/src/protons.rs`, `crates/core/src/settings.rs`, `crates/cli/src/auth.rs`,
`crates/app/src/login.rs`, `crates/app/src/work.rs`, `crates/cli/src/main.rs`,
`crates/gui/src/main.rs`, `crates/core/src/library.rs`, `crates/core/src/playtime.rs`,
`crates/core/src/achievements.rs`, `crates/core/src/overview.rs`, `crates/core/src/offline.rs`,
`crates/core/src/installer/plan.rs`

Where sessions and keys may be, who may be asked what, and what a person is told of it. A *secret* is
a GOG or Epic session, or an API key (SteamGridDB's, Steam's). [SECURITY.md](../../SECURITY.md) tells
the person the same protections: it changes in the same commit.

## Secrets

- **Secrets live in the system keyring** (owner), or, once the person turned on **Sign-in without the
  keyring**, in `<data>/secrets`; always through `credentials`. Never in another file, a log, an error
  message or a process argument. With no keyring, and the files not chosen, nothing is stored. Refused:
  a file encrypted by Slatty, whose key the same user could read.
- **Three exceptions, each because the program it serves takes a secret no other way:**
  - Comet's sessions, in a 0600 file of a folder of `$XDG_RUNTIME_DIR` checked to be the user's alone,
    deleted as soon as Comet listens;
  - the code that signs an Epic game in, in its arguments, asked for just before the start, good once
    and for five minutes, never logged nor shown by `launch-spec`;
  - an Epic game's ownership token, in a 0600 file of its prefix, deleted when the game ends, else at
    its next launch.
- **The folder `<data>/secrets` is itself the choice.** No setting tells it, so that the window, the
  command line and a game's supervisor always agree. While it exists, the keyring is not opened. The
  folder is 0700 and each file 0600 from the moment it exists (`fsutil::write_private`).
- **Moving secrets changes nothing unless it can finish** (`credentials::move_secrets`): every session's
  refresh is held, every secret read first, the new copies complete before the old ones go. A keyring
  that cannot be read or written refuses the move, either way.
- **A sensitive value is a `Secret`,** whose `Debug` hides it.
- **An error never carries an address:** a `reqwest` error becomes `Error::network`, as some of GOG's
  addresses hold a token. Requests go through `http::client`, which tells no server where a redirect
  came from.
- **An address read from an answer is not trusted with a token.** GOG's account token goes to one only
  through `http::gog_only`: `https://`, on `gog.com`. Epic's goes to the addresses written in Slatty's
  code alone.
- **A session is refreshed under a lock shared by every process.** Epic's refresh token is spent by its
  first answer: two refreshes at once would sign the person out.
- **Work acts for the account it began with:** its requests load credentials with `Account::load_for`,
  which refuses once another account is signed in, and its late results are dropped. Downloads, updates
  and other changes to installed games are the exception: they act for the account signed in when they
  start.
- **Every Slatty process turns its core dumps off first thing,** on Linux (`platform::no_core_dumps`,
  owner), and what it starts inherits that. Programs that never see a secret and may outlive Slatty, the
  Steam client and what the desktop opens, get theirs back (`platform::with_core_dumps`). Refused:
  Linux's flag that forbids any dump, which hides Slatty from the tools that measure and debug it.
  [ADR-0037](../adr/0037-core-dumps-kept-off.md) has the reasons.
- **Slatty never sees a password** (owner). The person signs in to GOG or Epic in their browser and
  pastes back the address or the code it ends on, which is never logged nor shown. Refused: a web view
  inside Slatty, where nobody can check whose page it is.

## Privacy

- **No telemetry, ever** (owner): no usage statistics, no crash report sent.
- **A new host has a switch in Settings, off until turned on, and a line in SECURITY.md's** [What leaves
  your computer](../../SECURITY.md#what-leaves-your-computer) (owner). A host is new when it is neither
  GOG's nor a download server that GOG names; a request by a program Slatty starts counts as Slatty's.
  For Epic's services, the switch is being signed in to Epic. Two such programs have a line and no
  switch: umu, which asks Valve for its runtime, and the fixes that come with Proton builds.
- **GOG learns nothing of what a person owns elsewhere** (owner), not even to find a cover. Every request
  to GOG about a game checks its id with `paths::check_game_id`, which accepts GOG's alone. A GOG game is
  paired with its Steam twin from what GOG says of the GOG game, never by asking about the Steam one.
- **Slatty's folders are 0700 and its database 0600,** set again at every start (`Dirs::keep_private`,
  `Db::open`).

## For tests and agents

- **No test reads or writes the real keyring;** the move is tested against a fake one. Test data is
  visibly fake: `[FAKE]` titles, made-up ids and tokens.
- **An agent never asks for, reads, prints or copies a secret** or the address a sign-in ends on: the
  person signs in.

## Not built yet

- **Core dumps on Windows** are to be settled with the interface there (Stage 5) or with the crash
  reports. Until then nothing is done, and SECURITY.md says so.
- **A crash leaves a report on the computer,** without any secret, which the person may attach to an
  issue: the [quality bar](../ROADMAP.md#quality-bar) asks for it. Until then a crash leaves nothing.
