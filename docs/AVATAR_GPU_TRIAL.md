# AI PINTAR 2.0 — GPU Avatar Trial Design (No publishing)

## Purpose
Test a non-D-ID talking-avatar path without modifying the existing pipeline or enabling publishing. This document is a trial design, not a verified live GPU integration.

## Candidate paths
1. **First visual smoke test:** an existing SadTalker Hugging Face Space, via browser. This is a manual proof of output quality and upload/download compatibility, not an unattended production host. Free Spaces may queue, fail, or have small daily quotas.
2. **Integration candidate:** Modal serverless GPU function running a pinned SadTalker container. Modal Starter currently advertises $30/month compute credits; these are not guaranteed permanent, and billing protection/budget limits must be set before deployment. Do not deploy or run paid compute until the operator explicitly confirms and sets budget/limits.
3. **Alternative:** Hugging Face ZeroGPU Space; free daily quota is small (documented at 5 minutes for free accounts) and hosting eligibility has account-age/verification constraints. Not suitable for daily production.

## Pipeline integration target
Keep provider isolated behind an adapter:
- Input: narration audio path, master portrait URL or file, output MP4 path.
- Output: MP4 plus structured result (provider, status, elapsed, dimensions, error).
- Validate raw presenter stream/duration with existing presenter QC.
- Compose as inset with FFmpeg, alongside footage, subtitles and narration/music.
- Publishing remains disabled; this trial must not queue Buffer or post to social accounts.

## Trial acceptance gates
1. Confirm provider can be accessed without entering payment details or enabling billable usage (if not, stop).
2. Render one 5–10 second portrait/audio sample only, using a permitted portrait and audio.
3. Download result and check file existence, video stream, dimensions, duration, audio/lip-sync, face stability and visual artifacts.
4. Test adapter with mocked success/failure/timeouts offline.
5. Integrate only after a live render passes. No claims of live success before artifact inspection.

## Suggested free smoke-test links
- Hugging Face SadTalker Space: https://huggingface.co/spaces/vinthony/SadTalker
- SadTalker project: https://github.com/OpenTalker/SadTalker
- Modal pricing/Starter credits: https://modal.com/pricing
- HF ZeroGPU docs: https://huggingface.co/docs/hub/main/spaces-zerogpu

## Risks / stop conditions
- GPU quota or queue prevents rendering.
- The Space/API is unavailable or its interface changes.
- Terms/licensing or data privacy are unsuitable for the presenter assets.
- Any billing/credit-card prompt appears: stop, do not proceed without explicit approval.
- The existing production workflow is unchanged; this document alone does not integrate the engine.
