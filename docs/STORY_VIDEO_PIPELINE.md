# AI PINTAR Story-Video Pipeline Redesign

## Goal
Make the primary production path a vertical story video that does not depend on a talking-avatar render. SadTalker remains an optional secondary path.

## Format (target 35–50 seconds)
1. Hook (0–3s): bold curiosity/surprise, accurate and not misleading.
2. Context (3–10s): explain what the claim/topic is.
3. Main explanation (10–30s): 3–5 visual scenes, short sentences.
4. Practical takeaway (30–45s): usable tip or conclusion.
5. Brand/CTA (last 2–3s): AI PINTAR identity.

## Pipeline
1. Topic selection and research/checking
2. Script and scene plan (structured JSON)
3. TTS narration (provider adapter; output WAV/MP3)
4. Scene visual generation or approved stock asset acquisition
5. 9:16 scene assembly with FFmpeg
6. Indonesian subtitles (SRT) and optional burn-in
7. Cover generation + QC checklist
8. Export draft; publishing remains disabled until explicitly configured/approved

## Draft scene JSON
```json
{
  "title": "AI ...",
  "hook": "...",
  "narration": "...",
  "scenes": [
    {"id": 1, "duration": 7, "image": "assets/scene_01.jpg", "caption": "Short caption"},
    {"id": 2, "duration": 8, "image": "assets/scene_02.jpg", "caption": "Short caption"}
  ],
  "audio": "assets/narration.wav",
  "subtitle": "assets/subtitles.srt",
  "cover": "assets/cover.jpg"
}
```

## Brand defaults
- Vertical 1080x1920, 9:16
- Indonesian narration
- Dynamic scene imagery; no persistent avatar required
- High-contrast, legible subtitles, safe margins
- Strong but truthful cover title; avoid unsupported sensational claims
- AI PINTAR logo/brand ending
- Target duration 35–50 seconds; short test renders first

## QC gates
- Verify narration and factual claims
- Confirm every scene asset exists and is licensed/usable
- Audio intelligible; no clipping
- Subtitles accurate, not obscuring key visuals
- 1080x1920 output; inspect rendered MP4
- Cover matches video
- No automatic publishing before credentials, platform checks, and user approval

## Status
This branch is an implementation scaffold and design specification. TTS, image generation, final render, and publishing integrations still require provider-specific credentials and runtime tests.
