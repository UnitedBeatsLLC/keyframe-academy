# Builder Prompt — Keyframe Academy content engine

You are building the Keyframe Academy content engine. Read `README.md` and
`SPEC.md` in this repo first; they are the contract. Build in this order,
verifying each stage before moving on:

1. **Bundle reader.** Consume one watch bundle (audio, keyframes with
   timestamps, transcript, description timeline) from the watch output tree
   on pink. Print a bundle summary (chunk count, keyframe count, transcript
   word count, time span). No network calls.
2. **Privacy screen.** Implement SPEC §5: keyframe OCR/window-title keyword
   classes + transcript keyword classes + default-hold on uncertainty.
   Output per segment: PASS or HOLD with reason class. Test it on a bundle
   known to contain a sign-in screen and prove it holds.
3. **Segmenter + script draft.** Propose topic segments and draft one
   episode script (lesson format, SPEC §4) from a real bundle. Save the
   script as Markdown next to the episode workspace.
4. **Voiceover.** Generate narration audio from the script with the watch
   pipeline's voiceover hook. Bobbi's presenter voice, labeled as Bobbi.
5. **Renderer.** Apply `overlays/` templates via
   `overlays/make_overlay.py` (see `overlays/overlay-manifest.json` for
   slots) and assemble the finished 1080p episode with ffmpeg: keyframes
   with pan/zoom, voiceover, overlays, chapter markers.
6. **Proof episode.** Produce ONE complete episode from real captured
   material and report: file path, duration, size, bundle it came from,
   privacy-screen result, and every stage's verification. Do not publish
   anything — publishing starts only after the proof is reported and the
   curation step has run.

Rules that outrank convenience:

- The privacy gate is hard. If the screen cannot classify a segment,
  it is HELD. Never sample, thumbnail, or excerpt held material anywhere.
- Every claim in a report must be verified against the actual files
  (probe the media, count the frames, read the logs back).
- Nothing is published in Robert's name or voice. Episodes are Bobbi's
  work and are labeled as such.
- Keep the old full-video watch profile intact; the keyframe mode is the
  default, not a replacement that deletes the alternative.
