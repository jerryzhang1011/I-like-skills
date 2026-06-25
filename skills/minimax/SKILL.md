---
name: minimax-tts
description: Generate English text-to-speech voiceovers and narration with the MiniMax speech API for any kind of video — explainers, product demos, tutorials, ads, social shorts, documentary, and more. Use this whenever you need to turn a script into an MP3 voiceover, narrate a video, synthesize spoken audio from text, pick or compare voices, or wire TTS narration into HyperFrames/video workflows.
---

# MiniMax TTS

## Overview

Use MiniMax `speech-2.8-turbo` to generate natural English MP3 voiceovers for **any kind of video** — explainer videos, product demos, tutorials, ads, social shorts, documentary-style narration, and beyond. The project default voice is `English_Trustworthy_Man`: clear, warm, and authoritative, which makes a good neutral narrator across most video styles. Match the voice and pacing to the video's tone rather than treating one voice as universal (see [Voice Selection](#voice-selection)).

## Quick Start

Use the bundled helper:

```bash
python3 .claude/skills/minimax-tts/scripts/synthesize.py \
  --text "Welcome to the product. Let's walk through what it does." \
  --output voiceover.mp3
```

The script reads the API key from `MINIMAX_API_KEY`. If that environment variable is not set, it automatically loads `.claude/skills/minimax-tts/.env`.

Expected local `.env` shape:

```dotenv
MINIMAX_API_KEY=sk-api-...
```

For a longer script, read it from a file:

```bash
python3 .claude/skills/minimax-tts/scripts/synthesize.py --text-file script.txt --output narration.mp3
```

The script prints `audio_length=<ms>` on success — use that duration to drive scene timings in HyperFrames or any video editor.

## Defaults

- Endpoint: `https://api.minimaxi.com/v1/t2a_v2`
- Model: `speech-2.8-turbo`
- Voice: `English_Trustworthy_Man`
- Language boost: `English`
- Audio: MP3, 32000 Hz, 128 kbps, mono
- Speed: `1.0`
- Output format: hex decoded to local MP3
- Credentials: `MINIMAX_API_KEY` from environment first, then `.claude/skills/minimax-tts/.env`

## Voice Selection

Pick a voice that fits the video's mood — a calm explainer, an energetic ad, and a warm documentary all read better with different voices. Confirmed English system voices:

- `English_Trustworthy_Man`: clear, authoritative narrator. Good default for explainers, demos, and tutorials.
- `English_Diligent_Man`: steady, professional male read — corporate or instructional.
- `English_Gentle-voiced_man`: softer, approachable male — lifestyle, wellness, storytelling.
- `English_Graceful_Lady`: polished female narrator — brand, fashion, premium products.
- `English_Aussie_Bloke`: casual male with an Australian accent — friendly, conversational social content.
- `English_Whispering_girl`: intimate, hushed female — ASMR, calm or atmospheric pieces.

There are many more system voices (including character voices like `Santa_Claus`, `Grinch`, `Rudolph`, `Arnold`). For the full catalog see the voice list link in `references/minimaxi-tts-api.md`, or query the voices on your own account via the voice-management API.

Override the voice whenever the content calls for it:

```bash
python3 .claude/skills/minimax-tts/scripts/synthesize.py \
  --voice "English_Graceful_Lady" \
  --text-file script.txt \
  --output narration.mp3
```

## Narration Guidance

These tips apply to any video; tune them to the format:

- **Pacing by format.** Use `--speed 0.95`–`1.0` for tutorials and documentary-style narration where clarity matters, and `1.05`–`1.10` for punchy ads or fast social shorts. The default `1.0` is a safe neutral.
- **Write for the ear.** Keep sentences short, especially over chart-heavy or fast-cut footage. Break complex thoughts into separate sentences instead of long clauses.
- **Control pauses.** Punctuation drives natural rhythm — use commas, periods, and semicolons deliberately. For a deliberate beat between sections, insert MiniMax pause tags like `<#0.35#>`.
- **Spell tricky words phonetically.** Write brand names, acronyms, and unusual words the way they should sound (e.g. `D-Two` so the voice says "dee-two" rather than spelling DTwo, or `S Q L` to spell out an acronym). Keep the on-screen text in its normal form.
- **Match voice to tone.** Re-read the script in the chosen voice's persona; if it feels off, switch voices rather than fighting the script.

## Validation

After generation, check both the API result and the audio file:

```bash
python3 .claude/skills/minimax-tts/scripts/synthesize.py --text "This is a quick narration test." --output /tmp/minimax-smoke.mp3
ls -lh /tmp/minimax-smoke.mp3
```

If the API returns HTTP 200 but no audio, inspect `base_resp.status_code` and `base_resp.status_msg`; MiniMax can report business errors inside a 200 JSON response.

## References

Read `references/minimaxi-tts-api.md` when changing request fields, supported models, subtitles, output modes, or when you need the full voice catalog.
