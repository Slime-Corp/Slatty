# The files of games, written, changed and deleted

Concerns: `crates/core/src/installer.rs`, `crates/core/src/installer`, `crates/core/src/galaxy.rs`,
`crates/core/src/patches.rs`, `crates/core/src/patches`, `crates/core/src/maintenance.rs`,
`crates/core/src/setup.rs`, `crates/core/src/offline.rs`, `crates/core/src/added.rs`,
`crates/core/src/emulated.rs`, `crates/core/src/install.rs`, `crates/core/src/gameinfo.rs`,
`crates/core/src/galaxy_service.rs`, `crates/core/src/epic/install.rs`,
`crates/core/src/epic/install`, `crates/core/src/epic/download.rs`, `crates/core/src/protons.rs`,
`crates/core/src/steam`, `crates/core/src/fsutil.rs`, `crates/core/src/lock.rs`,
`crates/core/src/paths.rs`, `crates/core/src/store.rs`, `crates/core/src/play.rs`

What Slatty may touch on a person's disks, and in what order. A game's *install record* lists the files
Slatty installed; its *prefix* is the Wine folder it runs in. Saves are on [their page](saved-data.md).

## Which game, which path

- **A game's id is checked before it names a path.** `store::of` refuses what is unsafe in a file name;
  `paths::check_owned_id`, before anything that installs, records or deletes files, Steam's games too;
  `paths::check_game_id`, before a request to GOG, all but GOG's.
- **Steam's files are read, never written,** but for the links to Slatty's Proton builds in
  `compatibilitytools.d`, once **Share with Steam and Heroic** is on, and, in the folder of a Valve
  Proton build, what its own script would do before an isolated launch. Its files that hold secrets, which
  [SECURITY.md](../../SECURITY.md#steam) lists, are never read.
- **A path from outside goes through `installer::safe_relative`:** GOG's and Epic's manifests,
  installers, archives added by hand.
- **Nothing is written or deleted through a link that leads out of the game's folder:** each write and
  each deletion there asks `installer::refuse_outside` or `installer::leads_inside` first. Games,
  installers and archives can plant such links.
- **A file that a game can write is read with `fsutil::read_game_file`,** Steam's with `steam::open`:
  a pipe in its place would block the thread for ever, a huge file fill the memory.

## Writing

- **One operation at a time on a game:** what changes its files, its record or its saves, and playing it,
  holds `lock::game` from its first look to its end. A second one, from any process, is refused. The
  lock counts as held while a game that a closed or crashed Slatty started still runs.
- **A file is written under another name, then renamed** (`fsutil::write_atomic`, `temp_sibling`), and a
  new game's folder appears only once every file is verified. A folder already there is not adopted,
  unless it carries Slatty's mark for the same game (`installer::STAGED_MARK`).
- **Before the rename, a file is flushed to the disk:** on Linux those of 1 MiB or more
  (`installer::SYNCED_FROM`), then the whole filesystem once at the end; on Windows every file (owner),
  as it has no such call. A resumed install trusts the size of those of 1 MiB or more alone, and checks
  the smaller ones again.
- **A Linux build is read out of GOG's offline installer, never run,** and an archive added by hand is
  unpacked the same way.
- **What a newer Slatty wrote is not changed:** whatever would change a game's record asks
  `installer::check_writable` first ([stored formats](saved-data.md#stored-formats)).
- **An operation refuses when something looks wrong:** a folder missing or empty (its drive may not be
  mounted), an update left unfinished, too little room, a job whose folder is gone. It never starts over
  on another disk.

## Files the person changed

[ADR-0046](../adr/0046-game-files-the-person-changed.md) has the cases weighed.

- **A file is Slatty's only while its size and date are those of the install record** (owner). One in
  another state, or of which nothing is noted, counts as the person's. Refused: a hash of each file, which
  would read the whole game at each uninstall.
- **Repair and updates copy it, then go on** (owner), an update being any change of build, language or DLC.
  The copy, by `Keeper::keep` to `<data>/backups/games/`, comes right before the file is replaced or
  deleted, not earlier: the person may change it until then. If the copy fails, the file stays and the
  operation stops. A file the person added where the new build has one is copied too; a damaged one
  (the record's size and date, but a wrong content) is repaired without a copy.
- **What can refuse does so before anything changes** (`Keeper::ready`): a file that cannot be read, so
  not copied, and the room for the new files and the copies together. The one exception: a repair cannot
  count the copy of a changed file of the right size beforehand, and stops there if the disk fills.
- **The person is told where the copies are,** also when the operation then fails or is paused
  (`Error::Copied`): code that acts on an error's kind looks at `Error::cause`.
- **The first update of a game never noted,** installed by 0.2.0, reads its files and compares them with
  the installed build and the new one before copying any; so does a later one for the files whose date
  changed. If the store cannot be reached for now, the update stops.

## Deleting

- **An uninstall deletes only files still as Slatty installed them** (owner), then the folders left
  empty; the whole list is checked first. The person's files stay, and are listed.
- **It is refused until every file was looked at once** (`InstallRecord::examined`, owner): by an install,
  or by a Verify, a repair or an update that went to its end.
- **A prefix stays unless its deletion is asked for.** Then it must be the very folder Slatty made for
  that game, and what holds saves in it is copied first (`maintenance::back_up_prefix`): its `users`
  folder, Wine's registry files, `C:\ProgramData`.
- **Of a game added by hand, only the files Slatty unpacked are deleted,** while they are as unpacked; of
  an emulated game, none. An offline installer already there under the same name is never replaced.
- **Slatty never deletes a backup.** They grow without bound, which is [debt](../debt.md).

## Tests

- **What writes or deletes a person's files has a test,** under `Dirs::under`, never `Dirs::from_system`.

## Not built yet

- **Slatty's installed games in Steam's library** (owner), at Stage 6: a setting, off until turned on;
  Steam's shortcuts written only while Steam is closed, copied first, only Slatty's own entries changed.
  Until then Slatty writes nothing there.
- **Mods never change a game's installed files** (owner): laid over them at launch, from Stage 10.
