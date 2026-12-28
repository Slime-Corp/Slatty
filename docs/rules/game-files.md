# The files of games, written, changed and deleted

Concerns: `crates/core/src/installer.rs`, `crates/core/src/installer`, `crates/core/src/galaxy.rs`,
`crates/core/src/patches.rs`, `crates/core/src/maintenance.rs`,
`crates/core/src/setup.rs`, `crates/core/src/offline.rs`, `crates/core/src/added.rs`,
`crates/core/src/emulated.rs`, `crates/core/src/install.rs`, `crates/core/src/gameinfo.rs`,
`crates/core/src/galaxy_service.rs`, `crates/core/src/epic/install.rs`,
`crates/core/src/epic/install`, `crates/core/src/epic/download.rs`, `crates/core/src/protons.rs`,
`crates/core/src/steam`, `crates/core/src/fsutil.rs`, `crates/core/src/lock.rs`,
`crates/core/src/paths.rs`, `crates/core/src/store.rs`, `crates/core/src/play.rs`,
`crates/core/src/runner.rs`, `crates/core/src/platform.rs`, `crates/core/src/custom.rs`

A game's *install record* lists its files; its *prefix* is the Wine folder it runs in.
Saves are on [their page](saved-data.md).

## Which game, which path

- **A game's id is checked before it names a path.** `store::of` refuses what is unsafe in a file name;
  `paths::check_owned_id` also refuses Steam's games, before anything that installs, records or deletes
  files; `paths::check_game_id` refuses all but GOG's, before a request to GOG.
- **Steam's files are read, never written,** but for the links to Slatty's Proton builds in
  `compatibilitytools.d`, if **Share with Steam and Heroic** is on, and, in the folder of a Valve Proton
  build, what its own script would do before an isolated launch. Its files that hold secrets
  ([SECURITY.md](../../SECURITY.md#steam)) are never read. [Stage 6](../ROADMAP.md#4-stages) adds its
  shortcuts, on conditions.
- **A path from outside goes through `installer::safe_relative`:** GOG's and Epic's manifests,
  installers, archives added by hand.
- **Nothing is written or deleted through a link that leads out of the game's folder:** games,
  installers and archives can plant some. `installer::refuse_outside` comes before each write and each
  deletion, and looks at the folder that holds the file; `installer::leads_inside` tells where a path
  itself leads: a folder, a program, a link's target.
- **A small file that a game can write, read whole** (`goggame-*.info`, `start.sh`), is read with
  `fsutil::read_game_file`, which refuses a pipe, that would block for ever, and what is over 16 MiB.
  Steam's files are opened with `steam::open`.

## Writing

- **One operation at a time on a game:** what changes its files, its record or its saves, and playing
  it, holds `lock::game` from its first look to its end. A second one, from any process, is refused,
  also while a game that a closed or crashed Slatty started still runs.
- **A file is written under another name, then renamed** (`fsutil::write_atomic`, `temp_sibling`), and a
  new game's folder appears only once every file is verified. A folder already there is not adopted,
  unless it carries Slatty's mark for the same game (`installer::STAGED_MARK`).
- **Before the rename, a file is flushed to the disk:** on Linux those of 1 MiB or more
  (`installer::SYNCED_FROM`), then the whole filesystem once at the end; on Windows, which has no such
  call, every file (owner). A resumed install trusts the size of the large ones, and checks the others
  again.
- **A Linux build is read out of GOG's offline installer file by file, by ranged requests:** never run,
  nor downloaded whole first, which takes twice the room and resumes no file. Nor is an added archive
  run.
- **What would change a game's record asks `installer::check_writable` first:** a newer Slatty may have
  written it ([stored formats](saved-data.md#stored-formats)).
- **An operation refuses when something looks wrong:** a folder missing or empty (its drive may not be
  mounted), an update left unfinished, too little room. It never moves to another disk.

## Files the person changed

- **A file is Slatty's only while its size and date are those of the install record** (owner). One in
  another state, or of which nothing is noted, counts as the person's; a link counts by its own state,
  not by what it leads to. Repair and updates copy it, an uninstall leaves it, and so does any other
  deletion. Refused ([with others](../adr/0046-game-files-the-person-changed.md)): a hash of each file,
  which reads the whole game at each uninstall.
- **Repair and updates copy it, then go on** (owner). An update is any change of build, language or DLC;
  an install resumed once its folder is in place does the same. The copy, by `Keeper::keep` to
  `<data>/backups/games/`, comes right before the file is replaced or deleted: the person may change it
  until then. If the copy fails, the file stays and the operation stops. A file the person added where
  the new build has one is copied too; a damaged one (the record's size and date, but a wrong content)
  is repaired without a copy.
- **What can refuse does so before anything changes** (`Keeper::ready`, owner): a file that cannot be
  read, the room for the new files and the copies together. Only a repair cannot count beforehand the
  copy of a changed file of the right size, and stops there if the disk fills.
- **The person is told where the copies are** (owner), also when the operation then fails or is paused
  (`Error::Copied`, whose `Error::cause` says why).
- **The first update of a game never noted** (owner), installed by 0.2.0, compares its files with the
  installed build and the new one before copying any; so does a later one for the files whose date
  changed. The store out of reach for now stops the update. When it no longer offers the installed
  build, always so for a Linux build once a newer one is out, each such file is copied unless it is
  already the new build's.

## Deleting

- **An uninstall deletes only files still as Slatty installed them** (owner), then the folders left
  empty; the list is checked whole first. The person's files stay, and are listed.
- **It is refused until every file was looked at once** (`InstallRecord::examined`, owner): by an
  install, or by a Verify, a repair or an update that went to its end.
- **A prefix stays unless its deletion is asked for.** Then it must be the very folder Slatty made for
  that game, and what holds saves in it is copied first (`maintenance::back_up_prefix`): its `users`
  folder, Wine's registry files, `C:\ProgramData`, and the whole folder of an added game that its
  installer put there.
- **Of an added game, only the files Slatty unpacked are deleted,** while they are as unpacked; of an
  emulated game, none. An offline installer already there under the same name is never replaced.
- **Slatty never deletes a backup** (owner): they grow without bound ([debt](../debt.md)).
