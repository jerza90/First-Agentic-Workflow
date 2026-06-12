# Video Analysis Workflow

## Objective

Extract representative frames from a local video and summarize the visual story for repurposing into social media content.

## Tool

Use:

```powershell
python .\tools\extract_video_frames.py "C:\path\to\video.mp4" --output .\tmp\video_frames --count 6
```

## Steps

1. Locate the video file.
2. Extract representative frames into `tmp/video_frames/`.
3. Review frames in sequence.
4. Summarize:
   - Visual story
   - Main emotional angle
   - Likely hook
   - Platform-specific repurposing ideas
   - Any compliance risks
5. If the spoken language cannot be transcribed locally, ask the user for the transcript or key spoken lines.

## Notes

- Do not make medical claims from visuals.
- For skincare, health, baby care, supplements, or wellness content, use cautious language such as "appears", "routine", "experience", or "before/after story".
- If affiliate content is involved, include disclosure in generated captions.
