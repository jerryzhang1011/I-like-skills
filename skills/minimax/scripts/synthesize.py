#!/usr/bin/env python3
"""Generate MiniMax TTS MP3 audio for video narration."""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path


DEFAULT_ENDPOINT = "https://api.minimaxi.com/v1/t2a_v2"
DEFAULT_MODEL = "speech-2.8-turbo"
DEFAULT_VOICE = "English_Trustworthy_Man"
DEFAULT_ENV_FILE = Path(__file__).resolve().parents[1] / ".env"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Synthesize an English MP3 voiceover with MiniMax TTS.")
    text_group = parser.add_mutually_exclusive_group(required=True)
    text_group.add_argument("--text", help="Text to synthesize.")
    text_group.add_argument("--text-file", help="UTF-8 text file to synthesize.")
    parser.add_argument("--output", required=True, help="Output MP3 path.")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help=f"MiniMax voice_id. Default: {DEFAULT_VOICE}")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"MiniMax model. Default: {DEFAULT_MODEL}")
    parser.add_argument("--endpoint", default=DEFAULT_ENDPOINT, help=f"API endpoint. Default: {DEFAULT_ENDPOINT}")
    parser.add_argument("--speed", type=float, default=1.0, help="Speech speed. Recommended range: 0.95-1.10.")
    parser.add_argument("--volume", type=float, default=1.0, help="Speech volume.")
    parser.add_argument("--pitch", type=int, default=0, help="Speech pitch.")
    parser.add_argument("--sample-rate", type=int, default=32000, help="Audio sample rate.")
    parser.add_argument("--bitrate", type=int, default=128000, help="Audio bitrate.")
    parser.add_argument("--language-boost", default="English", help="Language boost value, or empty string to omit.")
    parser.add_argument("--api-key-env", default="MINIMAX_API_KEY", help="Environment variable containing API key.")
    parser.add_argument("--env-file", default=str(DEFAULT_ENV_FILE), help="Dotenv file to load when the API key is not already in the environment.")
    return parser.parse_args()


def parse_dotenv(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    values: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("\"'")
        if key:
            values[key] = value
    return values


def load_api_key(env_name: str, env_file: str) -> str:
    api_key = os.environ.get(env_name, "").strip()
    if api_key:
        return api_key
    values = parse_dotenv(Path(env_file).expanduser())
    return values.get(env_name, "").strip()


def load_text(args: argparse.Namespace) -> str:
    if args.text is not None:
        text = args.text
    else:
        text = Path(args.text_file).read_text(encoding="utf-8")
    text = text.strip()
    if not text:
        raise ValueError("Input text is empty.")
    return text


def build_payload(args: argparse.Namespace, text: str) -> dict:
    payload = {
        "model": args.model,
        "text": text,
        "stream": False,
        "voice_setting": {
            "voice_id": args.voice,
            "speed": args.speed,
            "vol": args.volume,
            "pitch": args.pitch,
        },
        "audio_setting": {
            "sample_rate": args.sample_rate,
            "bitrate": args.bitrate,
            "format": "mp3",
            "channel": 1,
        },
        "subtitle_enable": False,
        "output_format": "hex",
    }
    if args.language_boost:
        payload["language_boost"] = args.language_boost
    return payload


def call_minimax(endpoint: str, api_key: str, payload: dict) -> dict:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(
        endpoint,
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            body = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"MiniMax HTTP error {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"MiniMax network error: {exc}") from exc
    return json.loads(body)


def write_audio(response: dict, output_path: Path) -> None:
    base_resp = response.get("base_resp") or {}
    if base_resp.get("status_code") != 0:
        raise RuntimeError(f"MiniMax API error: {base_resp}")
    audio_hex = ((response.get("data") or {}).get("audio") or "").strip()
    if not audio_hex:
        raise RuntimeError(f"MiniMax response did not include audio: {response}")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(bytes.fromhex(audio_hex))


def main() -> int:
    args = parse_args()
    api_key = load_api_key(args.api_key_env, args.env_file)
    if not api_key:
        print(f"Missing API key. Set {args.api_key_env} or add it to {args.env_file}.", file=sys.stderr)
        return 2

    try:
        text = load_text(args)
        payload = build_payload(args, text)
        response = call_minimax(args.endpoint, api_key, payload)
        output_path = Path(args.output)
        write_audio(response, output_path)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    info = response.get("extra_info") or {}
    duration_ms = info.get("audio_length")
    size = output_path.stat().st_size
    print(f"Wrote {output_path} ({size} bytes, audio_length={duration_ms} ms)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
