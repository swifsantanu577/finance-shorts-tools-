# Finance Shorts Tools

A zero-cost, static browser tool for preparing and previewing narration scripts for India-focused YouTube Shorts.

## Current status

- Script editor with a 5,000-character limit.
- Device speech preview using the browser Speech Synthesis API.
- Language preference: English (India), Hindi, or English (UK fallback).
- Voice, speed, and pitch selection from voices installed on the device.
- Download/copy the script as text.
- No API key, backend, or paid service required.

## Important limitation

This version **does not export MP3/WAV audio**. Browser speech synthesis is playback-only and does not provide a reliable audio file output. It is not yet connected to Make or the FFmpeg rendering scenario. Do not treat a preview as a generated voiceover asset.

## Use on Android

1. Open the deployed GitHub Pages URL in current Chrome.
2. Paste a reviewed script.
3. Choose English (India) or Hindi and a voice available on the phone.
4. Tap **Preview voice**.
5. Download the script text if you need to keep it.

If a language voice is missing, install it through Android's text-to-speech settings. Voice availability depends on the device and installed speech services.

## GitHub Pages deployment

The workflow in `.github/workflows/pages.yml` deploys the repository root to GitHub Pages when pushed to the default branch. In the repository settings, set **Pages → Build and deployment → Source → GitHub Actions** if it is not already selected.

## Roadmap

1. Verify this page on the user's Android browser.
2. Add a genuinely downloadable, commercially usable Hindi/Indian-English TTS engine after verifying its model and dataset licenses and Android performance.
3. Add a secure audio handoff to Make.
4. Extend the FFmpeg scenario to combine approved voiceover, visuals, and captions.
5. Keep human approval before every public upload.

No video is published automatically by this repository.
