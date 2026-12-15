# Finance Shorts Tools

A zero-cost, static browser tool for preparing, recording, and exporting simple vertical YouTube Shorts on-device.

## Current features

- Script editor (5,000-character limit) and browser speech preview using installed device voices.
- English (India), Hindi, and English (UK fallback) voice selection where supported.
- Record your own narration through the phone microphone.
- Generate a 9:16 animated text visual with approximate timed captions.
- Download the result as a WebM video with narration audio.
- Download/copy the script as text.
- No API key, backend, or paid service required; recording and rendering happen in the browser.

## Use on Android

1. Open the page in an up-to-date Chrome browser.
2. Paste the fact-checked, approved script and set an on-screen headline.
3. Optionally preview the device's text-to-speech voice.
4. Tap **Record narration**, allow microphone access, read the script, then tap **Stop recording**.
5. Tap **Create & download Short** and keep the page open until rendering finishes.
6. Play the downloaded WebM and check audio, caption timing, spelling, and framing before publishing.

The generated captions are approximate: they are split into short word groups and timed evenly across the recording. Re-record or edit the script if the timing does not match your speech. The visual is an animated text design, not stock footage or AI-generated scenes.

## Compatibility and limitations

- WebM export requires a browser with MediaRecorder, canvas capture, microphone, and Web Audio support. Current Chrome on Android is the intended target; device/browser support can vary.
- Microphone permission is required for narration recording.
- Browser speech preview is playback-only; it is not exported as a voiceover file.
- The generated video is WebM, not MP4. YouTube accepts WebM uploads, but verify playback on your device before uploading.
- No video is sent to Make and no content is uploaded or published automatically.
- Financial claims and sources still require human fact-checking.

## GitHub Pages deployment

The workflow in .github/workflows/pages.yml deploys the repository root to GitHub Pages on pushes to the default branch. If needed, check Repository Settings → Pages → Build and deployment → Source → GitHub Actions.

## Roadmap

1. Verify the deployed page and WebM export on the user's Android phone.
2. Improve caption timing and visual templates based on real tests.
3. Add an approved local/free audio and video handoff to Make only if it can be done without paid services or unsafe credential exposure.
4. Keep human approval before every public upload.

No video is published automatically by this repository.
