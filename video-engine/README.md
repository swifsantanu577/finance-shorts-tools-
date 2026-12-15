# Offline Finance Shorts Renderer

This folder contains the first server-side production renderer.

## How it works
- Generates narration offline with eSpeak NG (Hindi or Indian English voice selection).
- Draws animated finance-themed scenes with Python + Pillow.
- Adds timed sentence captions and a moving progress indicator.
- Uses FFmpeg to encode a vertical 1080x1920 H.264/AAC MP4.
- No paid API, cloud TTS account, API key, or external stock footage is required.

## Run locally
Install Python 3, Pillow, FFmpeg and eSpeak NG, then:

```bash
python video-engine/render_short.py --headline "Why Your Salary Disappears" --script "Your full narration script here. Include several sentences for caption timing." --language en-IN --output output/short.mp4
```

Use `hi-IN` for Hindi narration. The voice is synthetic and functional, but eSpeak NG is a lightweight baseline rather than a premium natural voice. We should replace it with a higher-quality offline voice after testing model size, runtime and redistribution rights.

## GitHub Actions
Open Actions → Render Finance Short → Run workflow. Enter the headline, script and language. The MP4 is saved as a workflow artifact named `finance-short-mp4`.

The workflow also runs a sample render when files under `video-engine/` or the workflow itself change. Public repositories get free standard GitHub-hosted runner usage subject to GitHub's current terms.

This is a prototype renderer. Preview each output for pronunciation, caption wrapping, pacing and factual accuracy before approval. It does not publish to YouTube.
