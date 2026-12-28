# Rules in force

What a change to Slatty must respect, a page for each topic, with why and what was refused.

| Page | Topic |
|---|---|
| [secrets-and-privacy.md](secrets-and-privacy.md) | Tokens, passwords, what leaves the computer |
| [game-files.md](game-files.md) | The files of games: written, changed, deleted; prefixes |
| [saved-data.md](saved-data.md) | Cloud saves, the database, the formats of what is stored |
| [outside-knowledge.md](outside-knowledge.md) | What is known of GOG and Epic, what "Verified" means, code taken elsewhere |

```sh
python3 scripts/rules.py crates/core/src/play.rs   # the pages that concern a file
python3 scripts/rules.py                           # checks the pages; part of scripts/check.sh
```

- Before touching a topic, read its page. No page yet: [docs/adr/README.md](../adr/README.md) says which
  decision records still rule it.
- A change of rule changes its page in the same commit. Git keeps the old one. Where a page and the code
  disagree, follow the code and report it, unless the rule is under *Not built yet*.
- `(owner)` after a rule: only the project's owner changes it.
- A rule is one to four sentences: what holds and when, why, what was refused. How the code does it is in
  the code. A page stays under 1,000 words; past that, it is cut in two.
- A page is written by the change that first touches its topic, with its rules checked against the code.
