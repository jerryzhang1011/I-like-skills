# MiniMax TTS API Notes

Official docs:

- TTS HTTP: https://platform.minimaxi.com/docs/api-reference/speech-t2a-http
- Voice list: https://platform.minimaxi.com/docs/faq/system-voice-id
- Query account voices: https://platform.minimaxi.com/docs/api-reference/voice-management-get

## Endpoint

Use:

```text
POST https://api.minimaxi.com/v1/t2a_v2
```

Backup endpoint:

```text
POST https://api-bj.minimaxi.com/v1/t2a_v2
```

Use `Authorization: Bearer $MINIMAX_API_KEY` and `Content-Type: application/json`.

## Request Shape

Core non-streaming request:

```json
{
  "model": "speech-2.8-turbo",
  "text": "Welcome to the product. Let's walk through what it does.",
  "stream": false,
  "voice_setting": {
    "voice_id": "English_Trustworthy_Man",
    "speed": 1.0,
    "vol": 1,
    "pitch": 0
  },
  "audio_setting": {
    "sample_rate": 32000,
    "bitrate": 128000,
    "format": "mp3",
    "channel": 1
  },
  "subtitle_enable": false,
  "output_format": "hex",
  "language_boost": "English"
}
```

Supported model family in the docs includes `speech-2.8-hd`, `speech-2.8-turbo`, `speech-2.6-hd`, `speech-2.6-turbo`, `speech-02-hd`, `speech-02-turbo`, `speech-01-hd`, and `speech-01-turbo`.

## Response Handling

MiniMax may return HTTP 200 for business errors. Always check:

```json
"base_resp": {
  "status_code": 0,
  "status_msg": "success"
}
```

For non-streaming `output_format: "hex"`, decode `data.audio` from hex bytes and write it to an `.mp3` file.

## Useful English Voices

Confirmed English system voices (see the voice list link above for the full catalog, or query your account voices via the voice-management API):

- `English_Trustworthy_Man`: clear, authoritative narrator. Project default for explainers, demos, and tutorials.
- `English_Diligent_Man`: steady, professional male — corporate or instructional.
- `English_Gentle-voiced_man`: softer, approachable male — lifestyle, wellness, storytelling.
- `English_Graceful_Lady`: polished female narrator — brand, fashion, premium products.
- `English_Aussie_Bloke`: casual male with an Australian accent — conversational social content.
- `English_Whispering_girl`: intimate, hushed female — ASMR or calm, atmospheric pieces.

Character voices such as `Santa_Claus`, `Grinch`, `Rudolph`, and `Arnold` are also available for themed content.

Set `language_boost: "English"` in the request to improve English pronunciation and stability.
