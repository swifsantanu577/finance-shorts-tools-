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


## Automated MP4 renderer (new prototype)

The repository now includes `video-engine/render_short.py` and a GitHub Actions workflow at `.github/workflows/render-short.yml`.

- Renders a 9:16, 1080×1920 H.264/AAC MP4.
- Creates original animated finance-themed graphics, moving chart bars, headline and sentence captions.
- Generates narration offline with eSpeak NG (Hindi or Indian English voice selection).
- Does not require a paid API key or stock-footage subscription.
- Workflow artifact name: `finance-short-mp4`.

To use it, open **GitHub → Actions → Render Finance Short → Run workflow**, enter a headline, narration script and language, then download the MP4 from the completed run's Artifacts section.

**Known limitation:** eSpeak NG is a basic synthetic voice and is not the natural-sounding Kokoro voice we want for final production. This first renderer is a functional prototype; Hindi pronunciation, timing, visual quality and runtime still need validation. It does not yet connect automatically to Make/Sheets, the approval queue, or YouTube publishing. Do not treat it as production-ready until a successful MP4 artifact has been inspected.


## Automated cloud rendering and approval-gated upload

The repository now includes:
- `.github/workflows/render-short.yml`: manual, push-smoke-test, and Make-triggered rendering.
- `video-engine/prepare_inputs.py`: accepts structured JSON drafts from Make and applies the quality gate.
- `video-engine/render_short.py`: generates animated 9:16 scenes, timed captions, neural voiceover and H.264/AAC MP4.
- `.github/workflows/approve-and-upload.yml`: downloads a reviewed render and sends it to the Make upload webhook only when the approval input is explicitly `APPROVE`. `TEST` is a non-publishing webhook test mode.

### One-time GitHub trigger permission

The Make GitHub OAuth connection does not have the repository permission needed to dispatch Actions. The intended replacement is a fine-grained GitHub PAT stored in a Make HTTP API-key connection (never paste the token into this repository or into chat).

Grant access only to this repository:
- Actions: Read and write
- Contents: Read-only
- Metadata: Read-only

Use the token as a Bearer token in the HTTP connection's Authorization header. The Make scenario will call the GitHub workflow-dispatch endpoint.

### One-time upload webhook

Create a GitHub repository Actions secret named `MAKE_UPLOAD_WEBHOOK` containing the Make webhook URL. The upload workflow's default choice is `TEST`; choose `APPROVE` only after reviewing the MP4 artifact. Choose `public`, `unlisted`, or `private` visibility. The Make webhook must be configured with the YouTube upload module before actual publishing is enabled.

### Voice model notes

- Indian English: Piper with the Spicor English-India voice model (AGPL-3.0 model licence).
- Hindi: Piper with the Priyamvada Hindi voice model (see the model's own licence metadata).
- eSpeak NG is retained as a fallback if the selected Piper model cannot load.

The first neural-voice sample is a 38-second 1080×1920 MP4. Voice model licences and redistribution terms should be reviewed before monetised production; the model weights are downloaded at workflow runtime and are not committed to this repository.

No upload is performed merely by rendering. Public YouTube upload requires the explicit `APPROVE` action in the approval workflow.
