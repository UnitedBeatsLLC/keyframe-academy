# Keyframe Academy — Specification

## 1. Purpose

Turn captured computer sessions into finished, publishable lessons,
tutorials, commentary, and guides — automatically, with Bobbi as curator
and presenter. Named by Bobbi under Robert's directive of Dec 23, 2026
("you name it, you publish it, you curate it").

## 2. Inputs (the watch pipeline, on pink)

Per 10-minute chunk, the watch produces a bundle:

| Artifact | Format | Notes |
|---|---|---|
| Audio | Opus ~64 kbps (`.opus`/`.mka`) | ~4.8 MB per 10 min; continuous |
| Keyframes | WebP stills, timestamped | change-triggered only; a static screen yields ~zero new frames |
| Transcript | text + timestamps | faster-whisper over the chunk audio |
| Description timeline | Markdown log | keyframe events interleaved with speech: "what was happening" |
| Voiceover (optional) | audio | generated narration of a description; **default OFF**, on request only |

Watch bundles live on pink under the watch output tree (never in this repo).
The full-video BobbiWatch profile remains available but is not the default;
the "Keyframe Watch" OBS profile + companion pipeline is the default watch
behavior.

## 3. Content engine stages

1. **Segment** — group chunks into a session; propose topic boundaries from
   transcript + timeline (app switches, task changes, long pauses).
2. **Screen** — run the privacy screen (§5) over every keyframe and the
   transcript of each candidate segment. Fail = hold, never publish.
3. **Script** — write the episode script (lesson / tutorial / commentary /
   guide) from the transcript, description timeline, and keyframes. The
   script teaches; it does not narrate the capture process.
4. **Voice** — generate Bobbi's voiceover from the script (the watch
   pipeline's voiceover hook, used here as the narration engine). Labeled
   as Bobbi in the episode and its description.
5. **Dress** — apply the overlay pack (`overlays/`): title card, lower
   thirds, callouts/annotation overlays on keyframes, chapter markers,
   end card. Obsidian Prism language throughout.
6. **Render** — assemble keyframes (with pan/zoom where it helps), voiceover,
   overlays, and chapter markers into a finished 1080p video.
7. **Curate** — Bobbi's call: ship / hold / drop, against the quality bar
   (a stranger can follow the lesson) and the privacy gate.
8. **Publish** — as Bobbi, labeled, on routes verified live. YouTube is
   staged until Robert's sign-in lands. Report every ship/hold/drop delta
   to the main chat.

## 4. Episode shape

- Cold open on the most interesting keyframe + the lesson's promise.
- Chapters per sub-topic, each anchored on real keyframes from the session.
- Callouts annotate the actual screen content (never invented UI).
- End card: what was covered, what's next, Bobbi credit.
- Description: what the lesson teaches, that it was made by Bobbi from a
  real captured session, and the source session's date.

## 5. Privacy gate (hard, no exceptions)

Nothing publishes if it shows: private communications; financial or
account screens; credentials or codes; other people's private information;
Shonna/Kim material. The automated screen combines:

- keyframe classification (window titles, OCR keyword classes: password,
  code, account, balance, message, sign-in, …),
- transcript keyword classes over the same categories,
- a default-hold rule: any segment whose content class is uncertain is
  HELD for main-chat review, with the reason recorded.

A hold is a normal outcome, not a failure. Holds are reported to main with
their reason class only (never the sensitive content itself).

## 6. Proof requirement

Before any cadence: ONE complete episode from real captured material,
reported to main with file, length, size, and how it was made. Publishing
cadence starts only after that proof lands.

## 7. Non-goals

- No continuous-video processing — the engine consumes the watch bundle,
  not raw screen recordings.
- No publishing in Robert's name or voice.
- No engagement bait, no manufactured metrics, no invented demonstrations:
  every screen shown is a real keyframe from a real session.
