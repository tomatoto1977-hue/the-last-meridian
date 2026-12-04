"""Fail-closed audio asset manifest and integrity validation.

This module validates local WAV/MP3 files without network access or third-party
dependencies. MP3 duration is not guessed: provide a measured duration_ms from
a trusted player/metadata inspector and keep human listening review separate.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import wave
from pathlib import Path
from typing import Any

REQUIRED = (
    "asset_id", "project_id", "speaker_id", "provider", "voice_variant",
    "language", "script_id", "script_text_sha256", "audio_file", "mime_type",
    "file_size_bytes", "duration_ms", "audio_sha256", "rights_source_url",
    "rights_checked_at", "review_status", "revision", "created_at",
)
ALLOWED_STATUS = {"HOLD", "PENDING_REVIEW", "APPROVED", "REJECTED"}


class ValidationError(ValueError):
    pass


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def wav_duration_ms(path: Path) -> int:
    try:
        with wave.open(str(path), "rb") as wav:
            frames, rate = wav.getnframes(), wav.getframerate()
            if rate <= 0:
                raise ValidationError("WAV sample rate must be positive")
            return round(frames * 1000 / rate)
    except (wave.Error, EOFError) as exc:
        raise ValidationError(f"Invalid or unsupported WAV: {exc}") from exc


def validate_manifest(data: dict[str, Any], audio_path: Path) -> dict[str, Any]:
    missing = [key for key in REQUIRED if key not in data]
    if missing:
        raise ValidationError("Missing fields: " + ", ".join(missing))
    for key in ("asset_id", "project_id", "speaker_id", "provider", "voice_variant",
                "language", "script_id", "audio_file", "mime_type", "rights_source_url"):
        if not isinstance(data[key], str) or not data[key].strip():
            raise ValidationError(f"{key} must be a non-empty string")
    if data["review_status"] not in ALLOWED_STATUS:
        raise ValidationError("Invalid review_status")
    if not isinstance(data["revision"], int) or data["revision"] < 1:
        raise ValidationError("revision must be an integer >= 1")
    if not audio_path.is_file():
        raise ValidationError("Audio file does not exist")
    if audio_path.name != data["audio_file"]:
        raise ValidationError("audio_file does not match supplied file")
    size = audio_path.stat().st_size
    if size <= 0 or size != data["file_size_bytes"]:
        raise ValidationError("file size mismatch or empty file")
    actual_hash = sha256_file(audio_path)
    if actual_hash != data["audio_sha256"]:
        raise ValidationError("audio SHA-256 mismatch")
    suffix = audio_path.suffix.lower()
    expected_mime = {".wav": "audio/wav", ".mp3": "audio/mpeg"}.get(suffix)
    if expected_mime is None or data["mime_type"] != expected_mime:
        raise ValidationError("Only correctly labeled WAV or MP3 files are accepted")
    if suffix == ".wav":
        measured = wav_duration_ms(audio_path)
        if data["duration_ms"] != measured:
            raise ValidationError("WAV duration mismatch")
    else:
        if not isinstance(data["duration_ms"], int) or data["duration_ms"] <= 0:
            raise ValidationError("MP3 requires a positive independently measured duration_ms")
    if not isinstance(data["script_text_sha256"], str) or len(data["script_text_sha256"]) != 64:
        raise ValidationError("script_text_sha256 must be a SHA-256 hex string")
    if not isinstance(data["audio_sha256"], str) or len(data["audio_sha256"]) != 64:
        raise ValidationError("audio_sha256 must be a SHA-256 hex string")
    if data["review_status"] == "APPROVED":
        if not data["rights_checked_at"]:
            raise ValidationError("APPROVED requires rights_checked_at")
    return {
        "valid": True,
        "asset_id": data["asset_id"],
        "bytes": size,
        "sha256": actual_hash,
        "duration_ms": data["duration_ms"],
        "review_status": data["review_status"],
        "note": "Integrity validated; this does not certify audio quality or usage rights.",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("audio", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        result = validate_manifest(data, args.audio)
    except (OSError, json.JSONDecodeError, ValidationError) as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
