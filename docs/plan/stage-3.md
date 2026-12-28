# The rest of Stage 3 — Windows

Slatty on Windows 10 and 11 (x86-64) from the same code base, built and tested from Linux; Windows games
played directly, without Proton; what only Linux has stays Linux's
([ADR-0022](../adr/0022-windows-hosts.md)). Linux behaves as before at every milestone.

These come after Stages 5, 6 and 8, once [M3.3](m3.3.md)'s checks are done, and are planned again then,
with what Stage 8 adds that needs no Linux. What Slatty depends on Linux for, and the open questions, are in
[windows-port.md](../windows-port.md).

| Milestone | Delivers | Done when |
|---|---|---|
| M3.4 — Epic and Steam | Epic's games started directly and signed in; Steam found from the registry, its games listed, played, installed and uninstalled through its client, the one that runs found | The tests pass under Wine, and a person played one of each on Windows |
| M3.5 — Games added by hand | Programs, archives and installers added on Windows | The tests pass under Wine, and a person added and played one |
| M3.6 — Achievements | Comet on Windows, and whether GOG Galaxy's service is needed there ([open questions](../windows-port.md#open-questions)) | A person unlocked an achievement on Windows, reported to GOG |
| M3.7 — Packaging | A zip with `slatty.exe` and the licences, built by Nix; how Windows updates Slatty is decided. Nothing is published before M3.8 passes | The zip built by Nix runs on Windows |
| M3.8 — Real checks | The checks in [compatibility.md](../compatibility.md); the Windows parts of the user guide, of the command line's page, of [SECURITY.md](../../SECURITY.md) (where secrets and files are) and of the README | The [stage's exit](../ROADMAP.md#stage-3--windows--06) holds |

Before 0.6 is released, the stage closes with an audit of every dimension of the project. Mutation testing
(`cargo mutants`) comes first, on cloud sync, installs and uninstalls.
