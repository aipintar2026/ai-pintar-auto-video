# Story-video draft scaffold

1. Install FFmpeg and Python 3.
2. Create a JSON manifest based on `manifest.example.json`.
3. Place image/audio assets at the paths referenced by the manifest.
4. Run:

```bash
python story_video/assemble_draft.py manifest.json --output output/draft.mp4
```

This starter assembles still-image scenes into a 9:16 draft with narration audio. It does not yet create the script, TTS, visuals, subtitles, cover, or upload automatically.
