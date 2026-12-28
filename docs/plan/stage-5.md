# Stage 5 — The interface on uwui

What the resumption starts from. What the stage delivers and its exit are in the
[roadmap](../ROADMAP.md#stage-5--the-interface-on-uwui-windows-included--03); what Slatty asks of uwui is in
[uwui-needs.md](../uwui-needs.md), to be brought up to date first
([issue 9](https://github.com/Slime-Corp/Slatty/issues/9)).

## Before any code: a framing session

It builds nothing and cuts the stage into milestones. It reads the [debt](../debt.md), where many items are
paid by this stage, the roadmap's [open decisions](../ROADMAP.md#open), and the decision records on the
interface that the [index](../adr/README.md) names. Each milestone writes the page of rules of its topic, as
it touches it.

## First, still under Iced

In this order, so that the port starts from a known state
([ADR-0038](../adr/0038-long-operations-owned-by-the-core.md),
[ADR-0041](../adr/0041-data-fixes-and-a-watch-during-the-pause.md)):

1. Iced measured again with `slatty-measure`, on the high tier's new machine
   ([ADR-0043](../adr/0043-a-new-machine-for-the-high-tier.md)): the port is compared with these figures.
2. The rules of `slatty-app`'s `update` in pure models with their tests, free of any framework; the queue,
   the jobs' states and automatic updates in the core. 383 of the state's tests are in the Iced crate: they
   leave it, the queue's first.
3. Errors as data, which the front ends put into words. 327 carry an English sentence made in the core.
4. The choice between GOG's and Epic's paths in the core. The front ends repeat it about 30 times
   (`store::epic_app(id).is_some()`).
5. The Rust toolchain reviewed, and chrono, unmaintained, replaced.

Iced's figures must come out of these steps unchanged.

## Then the views

On uwui, in its signals over the pure models, with French and accessibility at level AA. Iced leaves
`Cargo.lock` at the end.

## To settle on the way

Found by a review of the whole repository on 2026-11-17, and still open:

- **An install queued, then resumed after the person changed account,** plans and downloads with the
  account signed in then, not the one it was queued for. For step 2.
- **About 49 writes to the database are made from the interface's thread.** For step 2.
- **`Message::keeps_lists` ties the lists' freshness to the kind of message,** not to the data they read.
- **The optional pieces that [ADR-0034](../adr/0034-what-slatty-is-to-become.md) wants as Cargo features are
  not built:** `slatty-core` has none. Cheaper once step 4 is done.
- **Two budgets contradict themselves:** "no frame missed at 240 Hz" allows 5 ms at the 99th percentile
  where a refresh lasts 4.17 ms; "lists made again ≤ 2.5 ms" fills most of such a frame if it runs on the
  interface's thread. The owner sets them again with the first figures.
