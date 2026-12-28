# Saves, and the data Slatty keeps

Concerns: `crates/core/src/cloud`, `crates/core/src/epic/cloud.rs`, `crates/core/src/epic/cloud`,
`crates/core/src/db.rs`, `crates/core/src/settings.rs`, `crates/core/src/stored.rs`,
`crates/core/src/installer/record.rs`, `crates/core/src/added.rs`, `crates/core/src/emulated.rs`,
`crates/core/src/epic/install.rs`

What may not be lost: a person's saves, and what Slatty cannot fetch again.

## Cloud saves

[cloud-saves.md](../cloud-saves.md) holds every case and the known limits: read it before touching
`crates/core/src/cloud`. The rules under them, for GOG and Epic alike:

- **What changed is told by the files' contents and a history for each file, never by dates:** they lie
  across machines, prefixes and copies. Refused: the last modified wins, as most launchers do; sending
  after each session only, which loses the saves made on another computer.
- **A conflict never settles itself:** the file stays as it is on both sides until the person chooses.
- **No save is replaced or deleted without a copy first,** on this computer as in the cloud, and it is
  looked at once more right before.
- **A deletion needs the person's permission,** given for that sync or by choosing the side where the file
  is gone. A folder that looks wrong (missing, empty, moved, made again) blocks deletions even then.
- **Nothing is sent when the end of a game's session is uncertain.**
- **The history moves only for a file really transferred,** or found by its content to be in sync: the same
  on both sides, or in the cloud what the last sync left, whose new hash is then noted. It is the
  account's alone.
- **A new case gets a test,** and its line in cloud-saves.md.

## The database

- **SQLite, one connection in each process behind a mutex** (`db::Db`): its queries stay short, and its
  guard is never held across an `.await`. Refused: an asynchronous layer or several connections, for one
  writer and small queries.
- **The schema changes only by adding to the end of `db::MIGRATIONS`.** One already there is never edited
  nor moved: people's databases ran it. Checked in part by
  `a_database_of_every_earlier_version_is_brought_up_to_date`.
- **A change to what a column means is a migration too,** which an older build refuses. So is a new value
  that older builds cannot read: a kind of runner, a platform, an emulator, a job's state. Without it,
  0.2.0 loses its whole library.
- **A setting needs no migration:** one whose value has a structure carries its own version, as the launch
  variables do; one whose meaning changes takes a new key.

## Stored formats

[ADR-0045](../adr/0045-how-stored-formats-evolve.md) lists what Slatty stores, and weighs each rule, all
of them the owner's.

- **A file kept that cannot be fetched again says its format,** `"format": N`, raised by any change to
  what it holds; one without it is at 1. A new kind of file starts with it. The install record has it; the
  files of added, emulated and Epic games get it with their first change. `added/<id>.installer`, a path
  alone, would take a new name.
- **A newer file is read without being rewritten, if it allows it:** `"readable_from": M` names the oldest
  format whose builds still read it rightly. Such a build plays the game and refuses all that would
  rewrite the file (`installer::check_writable`); automatic updates skip it. A file that does not allow it
  is not read at all, and is kept. Of a game's two files, the stricter decides.
- **A field that is not there means that nothing is known,** and the code acts as for the most cautious
  case: 0.2.0 drops the fields it does not know.
- **What can be fetched or made again has no format:** a cache that cannot be read counts as empty; a lost
  session, the person signs in again. `theme.toml` is the person's: Slatty never rewrites it, and refuses
  it whole for a key it does not know.

## Not built yet

- **A copy of the database before it migrates** (owner), with the first migration to come: whole and consistent
  (`VACUUM INTO`), readable by the user alone, under `<data>/backups/state/`, named after the version it
  holds; the three highest versions kept. If the copy fails, Slatty does not migrate, does not start, and
  says why. The [user guide](../user-guide.md) then gets the steps to go back to an older version. Until
  then nothing is copied: a migration does not ship without it.
- **One entry that cannot be read never hides the others** (owner): that game alone is shown as unreadable, and
  kept; while there is one, what deletes or reuses what no game seems to use refuses. It comes with the
  first change that needs it. Until then one bad row stops the whole library from being read.
- **Saves synchronised through a storage of the person's own** (owner), at Stage 8. The bench that
  interrupts a sync at every step comes before it.
