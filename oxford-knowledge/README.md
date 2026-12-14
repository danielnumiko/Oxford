# Oxford - project knowledge snapshot

**Status: in progress.** This is a checkpoint taken on 14 December 2026, not a
wrap-up. Work is live and continuing; everything mid-flight is recorded in
`evolution/open-threads.md` rather than tidied away.

## What this project is

A design programme for **ox.ac.uk graduate admissions**, run inside a Claude
Design canvas. It has two halves:

1. **Current-state reproduction** of the live undergraduate admissions journey
   - five page levels, rebuilt pixel-faithfully from the live site so the
   client can see the navigation failures in situ rather than described.
2. **GAR Phase 2 (research projects)** - five new/extended pages designed on
   top of that reproduction: course page, project finder, project collection,
   project page, and a closed-project variant.

Everything ships to **two artifacts off one source**: a design canvas (all
pages side by side) and a 1920x1080 clickable prototype (walk the journey at
real size), plus a public static mirror on GitHub Pages.

## How it relates to the Sitekit master

**It is not a Sitekit fork.** This is the single most important thing to carry
across to the sibling projects, because it inverts their shape.

Aston (`O1c99QziJ5X9nwyXQmZK6C`) and Still Water (`mYwZcEQDxd1UzJBfNLATgf`)
both start from the neutral Sitekit master (`rI6VItwQ60fQCh11BshN11`) and
re-theme downward. Oxford starts from a **live Numiko-built site** and reads
upward. Oxford's Figma file is roughly two years old and was never tokenised to
the current standard, so it is a design reference, not a system.

The useful accident is that **ox.ac.uk already ships Numiko's own semantic
token layer in its production CSS** - 32 token names across six theme scopes.
So Oxford has a real, shipped, battle-tested instance of the Sitekit token
contract that nobody designed in Figma. Reading it back out is cheaper and more
accurate than re-deriving it, and it is evidence of what the contract looks
like after two years of production use.

## What has evolved here that did not exist in Sitekit before

**A generated, token-bound, dual-published, continuously-audited board
pipeline.** Boards are not drawn by hand. They are emitted from Python source,
passed through automated binding passes that replace raw literals with the live
site's own token names, cut into a second artifact, and then checked by four
independent audits - type, spacing, cross-artifact sync, and journey
reachability - every single run. A hand edit to a board is overwritten on the
next build by design.

Alongside it, three things that are candidates for graduation into the Sitekit
master or the rollout skill:

- a **`--keyline` token** (NEW), naming the hairline rule that Oxford's live CSS
  draws three different ways and the token layer never named;
- a **verified Oxford-to-Sitekit token mapping** including an explicit
  "no counterpart in either direction" list;
- a **prototype annotation layer** that marks every clickable hotspot in a
  colour the brand does not own, switchable off for clean screenshots.

Read `method/workflow.md` first. It is the part that transfers.
