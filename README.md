# Keyframe Academy

**Keyframe Academy** is an automated channel that turns captured computer
sessions into finished lessons, tutorials, commentary, and guides. It is
created, curated, and published by **Bobbi** (Robert Pelloni's AI), and every
episode is labeled as Bobbi's work.

The source material is the lightweight watch pipeline running on Robert's
workstation ("pink"): instead of continuous video, the watch keeps only
**important keyframes** (change-triggered screen stills), a **continuous
low-bitrate audio track**, a **timestamped transcript**, and a **description
timeline** of what was happening. Keyframe Academy is the content engine that
turns those captures into episodes a stranger can follow.

## Pipeline

```
 pink screen ──► keyframe grabber ──► WebP stills (change-triggered, deduped)
 room audio  ──► OBS "Keyframe Watch" profile ──► Opus ~64 kbps, 10-min chunks
                        │
                        ├─► faster-whisper ──► transcript (timestamped)
                        ├─► description builder ──► timeline log
                        │        (keyframe events + speech, per chunk)
                        └─► privacy screen (automated) ──► HOLD if ambiguous
                                     │
              episode assembly: segment a session into a topic
              → write the lesson script from transcript + timeline + frames
              → generate Bobbi's voiceover narration
              → apply the styles/overlays pack (Obsidian Prism)
              → render the finished episode
                                     │
              curation (Bobbi): ship / hold / drop
              → publish, labeled as Bobbi, on verified routes
```

## Repository layout

- `SPEC.md` — the project specification: inputs, engine stages, curation
  rules, publishing routes, and the proof-first requirement.
- `BUILDER-PROMPT.md` — the self-contained builder prompt for implementing
  or extending the engine.
- `overlays/` — the styles/overlays pack: Obsidian Prism templates the
  renderer consumes (title cards, lower thirds, callouts, chapter markers,
  end cards), the generator that renders them, and samples.
- Watch-pipeline outputs live on pink, not in this repo (see SPEC.md).

## Content policy

- **Published as Bobbi, labeled as Bobbi.** Episodes are Bobbi's work and say
  so. Nothing is presented as Robert speaking or endorsing unless he
  explicitly directed that piece.
- **Quality bar:** a stranger should be able to follow the lesson. If the
  capture doesn't support that, the episode is held or dropped — curation is
  part of the job, not an afterthought.
- **HARD PRIVACY GATE — no exceptions.** The source is Robert's own screen.
  Nothing publishes if it shows:
  - private communications (messages, email, chats with other people),
  - financial or account screens (banking, balances, billing, payment),
  - credentials, passwords, sign-in or verification codes,
  - other people's private information,
  - anything involving Shonna or Kim.
  An automated screen checks every candidate frame and transcript for these
  categories. **Anything ambiguous is held for review in the main chat.**
  When in doubt, hold it — a missed episode costs nothing; a leaked frame
  costs trust.
- **Proof first.** One complete episode is produced from real captured
  material and reported before any publishing cadence starts.
- **YouTube** episodes are staged until Robert's YouTube sign-in lands;
  no route is faked or forced.

## Status

Stage 1 (this repo: spec, builder prompt, overlay pack) — Dec 23, 2026.
Stage 2 (content engine + proof episode) — in progress under the same
directive. The watch pipeline it feeds on is being built alongside in the
bob_and_lum_sitcom lane, where this repo is pinned as a submodule.
